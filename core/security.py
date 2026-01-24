from passlib.hash import bcrypt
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

def hash_password (password: str) -> str:
    return bcrypt.hash(password)

def verify_password (plain_pwd: str, hashed_pwd: str) -> bool:
    return bcrypt.verify(plain_pwd, hashed_pwd)


# -------------------------
# Access token (JWT)
# -------------------------

def create_access_token(
        user_id: UUID,
        expires_delta: Optional[timedelta] = None
) -> str:
    expire = datetime.now(timezone.utc) + (
        expires_delta
        if expires_delta
        else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    payload = {
        "sub": str(user_id),
        "exp": expire,
        "type": "access",
    }

    return jwt.encode(payload, settings.ACCESS_TOKEN_KEY, algorithm=settings.ALGORITHM)

def decode_token(token: str) -> dict:
    return jwt.decode(
        token,
        settings.ACCESS_TOKEN_KEY,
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





