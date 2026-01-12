from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # Load variables from .env file automatically
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Environment variables
    DATABASE_URL: str
    SECRET_KEY: str

    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE: int = 60 * 24 * 7  # 7 Days
    ENVIRONMENT: str = "development"

# Cache settings instance (FastAPI best practice)
@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()


