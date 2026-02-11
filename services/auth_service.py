from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from schemas.auth_schema import CreateUser, UserLogin
from models.user_model import User
from core.security import hash_password, verify_password

# =====================
# Domain Exceptions
# =====================

class UserAlreadyExistsError(Exception):
    pass

class InvalidCredentialsError(Exception):
    pass


# =====================
# Service Functions
# =====================


async def create_user(db: AsyncSession, data: CreateUser) -> User:
    email = data.email.lower()

    user = User(
        name=data.name,
        email=email,
        hashed_password=hash_password(data.password)
    )

    db.add(user)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise UserAlreadyExistsError("User already exists with this email")

    await db.refresh(user)
    return user


async def login_user(db: AsyncSession, data: UserLogin) -> User:

    stmt = select(User).where(User.email == data.email.lower())
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    print("LOGIN DATA:", data.email, data.password)

    if not user or not verify_password(data.password, user.hashed_password):
        raise InvalidCredentialsError("Invalid email or password")

    return user



