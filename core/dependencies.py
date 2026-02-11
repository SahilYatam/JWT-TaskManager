from fastapi import Depends, HTTPException, Cookie
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from jose import JWTError
from uuid import UUID

from db.database import get_db
from core.security import decoded_token
from models.user_model import User

async def get_current_user(
    secret_token: str | None = Cookie(default=None),
    db: AsyncSession = Depends(get_db),
) -> User:
    if not secret_token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    try:
        payload = decoded_token(secret_token)
        user_id: str | None = payload.get("sub")
        token_type: str | None = payload.get("type")

        if token_type != "access" or not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")

        user_uuid = UUID(user_id)

    except (JWTError, ValueError):
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    stmt = select(User).where(User.id == user_uuid)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user
