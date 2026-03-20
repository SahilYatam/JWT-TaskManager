from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)

from sqlalchemy.orm import DeclarativeBase

from core.config import settings

# =====================
# Base ORM class
# =====================

class Base(DeclarativeBase):
    pass

# =====================
# Async SQLAlchemy Engine
# =====================

engine: AsyncEngine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
    pool_pre_ping=True,
    pool_size=10,
    pool_timeout=20,
    connect_args={"timeout": 10},
)

# =====================
# Async Session Factory
# =====================

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

# =====================
# Dependency: DB session per request
# =====================

async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

print("DB URL:", settings.DATABASE_URL)