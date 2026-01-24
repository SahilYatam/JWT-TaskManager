from datetime import datetime, timedelta, timezone
from  uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from models.session_model import UserSession

from core.security import (
    generate_refresh_token,
    hash_refresh_token,
    create_access_token
)

from core.config import settings

async def create_session (db: AsyncSession, user_id: UUID):
    # Generate tokens
    refresh_token = generate_refresh_token()
    refresh_token_hash = hash_refresh_token(refresh_token)

    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=settings.REFRESH_TOKEN_EXPIRE
    )

    session = UserSession(
        user_id=user_id,
        refresh_token_hash=refresh_token_hash,
        expires_at=expires_at
    )
    db.add(session)
    await db.commit()
    await db.refresh(session)

    access_token = create_access_token(user_id)

    return access_token, refresh_token



class SessionNotFoundError(Exception):
    pass

class SessionExpiredError(Exception):
    pass


async def refresh_session(db: AsyncSession, refresh_token: str):
    token_hash = hash_refresh_token(refresh_token)

    stmt = select(UserSession).where(
        UserSession.refresh_token_hash == token_hash,
        UserSession.is_revoked == False
    )

    result = await db.execute(stmt)
    session = result.scalar_one_or_none()

    if not session:
        raise SessionNotFoundError("Invalid refresh token")

    if session.expires_at < datetime.now(timezone.utc):
        raise SessionExpiredError("Refresh token expired")

    # Revoke old session (rotation)
    session.is_revoked = True
    await db.commit()

    # Create new session
    return await create_session(db, session.user_id)


async def delete_session (db: AsyncSession, refresh_token: str):
    token_hash = hash_refresh_token(refresh_token)

    stmt = select(UserSession).where(
        UserSession.refresh_token_hash == token_hash,
        UserSession.is_revoked == False
    )
    result = await db.execute(stmt)
    session = result.scalar_one_or_none()

    if not session:
        return  # Already gone or invalid

    session.is_revoked = True
    await db.commit()



