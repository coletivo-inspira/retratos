"""Configurações de segurança e autenticação."""
import os
from datetime import timedelta
from secrets import token_urlsafe


def _secret_key() -> str:
    key = os.getenv("SECRET_KEY")
    production = os.getenv("RETRATOS_ENV", "development").lower() == "production"
    # Em desenvolvimento uma chave por processo evita distribuir um valor fixo.
    if key is None and not production:
        return token_urlsafe(48)
    if key is None or len(key.strip()) < 32:
        raise RuntimeError("Configure SECRET_KEY com uma chave aleatória de pelo menos 32 caracteres.")
    return key


SECRET_KEY = _secret_key()
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
if not 1 <= ACCESS_TOKEN_EXPIRE_MINUTES <= 1440:
    raise RuntimeError("ACCESS_TOKEN_EXPIRE_MINUTES deve estar entre 1 e 1440.")
ACCESS_TOKEN_EXPIRE = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

PASSWORD_MIN_LENGTH = 12
PASSWORD_MAX_LENGTH = 128

ROLE_USER = "user"
ROLE_CURATOR = "curator"
ROLE_ADMIN = "admin"
VALID_ROLES = [ROLE_USER, ROLE_CURATOR, ROLE_ADMIN]
