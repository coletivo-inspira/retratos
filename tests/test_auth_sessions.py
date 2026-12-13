"""Defensive tests for T002; synthetic users only."""
import asyncio
import json
from datetime import timedelta
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from fastapi import FastAPI
from pydantic import ValidationError

from app.dependencies.db import get_db
from app.routers.auth import router
from app.schemas.auth import UserRegisterRequest
from app.services import auth_service as service


async def post_json(app, path, value):
    # Run the ASGI entry point without a test-only HTTP client dependency.
    messages = []
    body = json.dumps(value).encode()
    sent = False

    async def receive():
        nonlocal sent
        if not sent:
            sent = True
            return {"type": "http.request", "body": body, "more_body": False}
        return {"type": "http.disconnect"}

    async def send(message):
        messages.append(message)

    await app({
        "type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1",
        "method": "POST", "scheme": "http", "path": path, "raw_path": path.encode(),
        "root_path": "", "query_string": b"", "headers": [(b"content-type", b"application/json")],
        "client": ("127.0.0.1", 1234), "server": ("test", 80),
    }, receive, send)

    status = messages[0]["status"]
    data = b"".join(m.get("body", b"") for m in messages[1:])
    return status, json.loads(data)


class AuthSessions(TestCase):
    def setUp(self):
        self.password = "uma senha de teste"
        self.user = SimpleNamespace(
            id=42, is_active=True, password_hash=service.hash_password(self.password)
        )

    def test_login_bearer_contract_and_password_change_revocation(self):
        app = FastAPI()
        app.include_router(router)
        app.dependency_overrides[get_db] = lambda: None
        email = "teste@example.com"
        with patch.object(service, "get_active_user_by_email", return_value=self.user), (
            patch.object(service, "get_user_by_id", return_value=self.user)
        ):
            status, data = asyncio.run(post_json(
                app, "/auth/login", {"email": email, "password": self.password}
            ))
            self.assertEqual(status, 200)
            self.assertEqual(set(data), {"access_token", "token_type", "expires_in"})
            self.assertEqual(data["token_type"], "bearer")
            token = data["access_token"]
            self.assertIs(service.get_current_user_from_token(None, token), self.user)
            self.user.password_hash = service.hash_password("outra senha de teste")
            self.assertIsNone(service.get_current_user_from_token(None, token))

    def test_expired_session_remains_invalid(self):
        token = service.create_access_token(
            {"sub": "42", "sv": service._session_binding(self.user.password_hash)},
            expires_delta=timedelta(seconds=-1),
        )
        self.assertIsNone(service.decode_access_token(token))

    def test_new_password_supports_unicode_beyond_bcrypt_limit(self):
        password = "á" * 50 + "1"
        hashed = service.hash_password(password)
        self.assertTrue(service.verify_password(password, hashed))
        self.assertFalse(service.verify_password(password[:-1] + "2", hashed))

    def test_existing_bcrypt_password_is_supported(self):
        password = self.password.encode("utf-8")
        legacy = service.bcrypt.hashpw(password, service.bcrypt.gensalt(rounds=4)).decode("ascii")
        self.assertTrue(service.verify_password(self.password, legacy))

    def test_registration_enforces_minimum_without_changing_login_shape(self):
        with self.assertRaises(ValidationError):
            UserRegisterRequest(name="Teste", email="teste@example.com", password="curta")
