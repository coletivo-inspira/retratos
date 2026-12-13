"""Privacy policies tested only with in-memory records and temporary files."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

from fastapi import UploadFile
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from starlette.datastructures import Headers

from app.database import Base
from app.dependencies.auth import get_curator_user
from app.models import Consent, ConsentType, Person, Photo, PhotoPerson, PhotoStatus, Story, Visibility
from app.repositories.public_photo_repository import get_public_photo_detail
from app.repositories.public_search_repository import public_search
from app.repositories.story_repository import list_public_stories_by_photo
from app.routers import consents, people, photos, stories
from app.services.photo_storage import save_photo_file


class PrivacyPolicyTest(TestCase):
    def setUp(self):
        engine = create_engine("sqlite+pysqlite:///:memory:")
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        self.db = Session(engine)
        self.addCleanup(self.db.close)
        self.db.add_all([
            Photo(id=1, file_name="a.png", file_path="synthetic/a", file_hash="a",
                  status=PhotoStatus.VALIDADA, visibility=Visibility.PUBLICA),
            Photo(id=2, file_name="b.png", file_path="synthetic/b", file_hash="b",
                  status=PhotoStatus.VALIDADA, visibility=Visibility.RESTRITA),
            Person(id=1, full_name="Identidade Autorizada"),
            Person(id=2, full_name="Identidade Reservada"),
            Person(id=3, full_name="Identidade Outra Foto"),
        ])
        self.db.flush()
        self.db.add_all([
            PhotoPerson(photo_id=1, person_id=1),
            PhotoPerson(photo_id=1, person_id=2),
            PhotoPerson(photo_id=2, person_id=3),
            Consent(photo_id=1, person_id=1, consent_type=ConsentType.PUBLICO),
            Consent(photo_id=2, person_id=3, consent_type=ConsentType.PUBLICO),
            Story(id=1, photo_id=1, title="Público", content="Sintético",
                  visibility=Visibility.PUBLICA),
            Story(id=2, photo_id=1, title="Restrito", content="Sintético",
                  visibility=Visibility.RESTRITA),
            Story(id=3, photo_id=2, title="Acervo reservado", content="Sintético",
                  visibility=Visibility.PUBLICA),
        ])
        self.db.commit()

    def test_detail_and_search_share_consent_policy(self):
        _, identities = get_public_photo_detail(self.db, 1)
        self.assertEqual([row.full_name for row in identities], ["Identidade Autorizada"])
        self.assertEqual([p.id for p in public_search(self.db, person_name="Autorizada")], [1])
        self.assertEqual(public_search(self.db, person_name="Reservada"), [])

    def test_public_story_requires_public_photo_and_public_story(self):
        self.assertEqual([s.id for s in list_public_stories_by_photo(self.db, 1)], [1])
        self.assertEqual(list_public_stories_by_photo(self.db, 2), [])
        self.assertIsNone(get_public_photo_detail(self.db, 2))

    def test_internal_routes_declare_curator_guard(self):
        internal_routes = [
            *consents.router.routes,
            *people.router.routes,
            *stories.router.routes,
            *(r for r in photos.router.routes if r.path.endswith("/people")),
        ]
        self.assertEqual(len(internal_routes), 7)
        for route in internal_routes:
            with self.subTest(path=route.path, methods=route.methods):
                self.assertIn(get_curator_user, [dep.dependency for dep in route.dependencies])

    def test_new_upload_keys_are_distinct_and_inside_storage(self):
        with TemporaryDirectory() as root, patch("app.services.photo_storage.STORAGE_ROOT", Path(root)):
            def save(content):
                return save_photo_file(UploadFile(
                    BytesIO(content), filename="retrato-sintetico.png",
                    headers=Headers({"content-type": "image/png"}),
                ))

            first_name, first_path = save(b"synthetic-first")
            second_name, second_path = save(b"synthetic-second")
            self.assertNotEqual(first_name, second_name)
            self.assertNotIn("retrato-sintetico", first_name)
            self.assertTrue(Path(first_path).is_relative_to(root))
            self.assertTrue(Path(second_path).is_relative_to(root))
            self.assertEqual(Path(first_path).read_bytes(), b"synthetic-first")
            self.assertEqual(Path(second_path).read_bytes(), b"synthetic-second")


if __name__ == "__main__":
    main()
