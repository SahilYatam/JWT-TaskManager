from passlib.context import CryptContext
from typing import Optional
from datetime import datetime, timedelta, timezone
from jose import jwt
from uuid import UUID
import secrets
import hashlib

from core.config import settings

# -------------------------
# Password utilities
# -------------------------

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password (password: str) -> str:
    return pwd_context.hash(password)

def verify_password (plain_pwd: str, hashed_pwd: str) -> bool:
    return pwd_context.verify(plain_pwd, hashed_pwd)


# -------------------------
# Secret token (JWT)
# -------------------------

def create_secret_token(
        user_id: UUID,
        expires_delta: Optional[timedelta] = None
) -> str:
    expire = datetime.now(timezone.utc) + (
        expires_delta
        if expires_delta
        else timedelta(minutes=settings.SECRET_KEY_EXPIRE_MINUTES)
    )

    payload = {
        "sub": str(user_id),
        "exp": expire,
        "type": "access",
    }

    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def decoded_token(token: str) -> dict:
    return jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM]
    )


# -------------------------
# Refresh token (OPAQUE)
# -------------------------

def generate_refresh_token() -> str:
    # Returns a cryptographically secure random string
    return secrets.token_hex(32)

def hash_refresh_token(refresh_token: str) -> str:
    # Hash refresh token before storing in DB
    return hashlib.sha256(refresh_token.encode()).hexdigest()





