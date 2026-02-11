from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # Load variables from .env file automatically
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Environment variables
    DATABASE_URL: str
    SECRET_KEY: str

    ALGORITHM: str = "HS256"
    SECRET_KEY_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE: int = 60 * 24 * 7  # 7 Days

    ENVIRONMENT: str = "development"
    ALLOWED_ORIGINS: str = "http://localhost:5173"
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = True

# Cache settings instance (FastAPI best practice)
@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()


