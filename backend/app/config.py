"""All app settings live here. Other files call get_settings() and never read env variables directly."""

from enum import StrEnum
from functools import lru_cache

from pydantic import PositiveInt, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppEnv(StrEnum):
    """Where the app is running."""

    DEVELOPMENT = "development"
    PRODUCTION = "production"


class Settings(BaseSettings):
    """Each field is filled from the environment variable with the same name (jwt_secret <- JWT_SECRET)."""

    model_config = SettingsConfigDict(
        env_ignore_empty=True,  # treat "KEY=" (empty) as not set
        hide_input_in_errors=True,  # never print setting values in error messages
    )

    # App
    app_env: AppEnv = AppEnv.DEVELOPMENT
    frontend_origin: str

    # Security
    jwt_secret: SecretStr
    jwt_expire_minutes: PositiveInt = 15
    encryption_key: SecretStr

    # Databases (these URLs contain passwords, so they are secrets too)
    database_url: SecretStr
    redis_url: SecretStr

    # First admin (only the seed script needs these)
    admin_email: str | None = None
    admin_password: SecretStr | None = None

    # AI services (optional until the phases that use them)
    openai_api_key: SecretStr | None = None
    groq_api_key: SecretStr | None = None
    pinecone_api_key: SecretStr | None = None
    pinecone_index: str = "clinic-guidelines"

    # LangSmith (off until personal details are removed from traces)
    langsmith_tracing: bool = False
    langsmith_api_key: SecretStr | None = None
    langsmith_project: str = "clinic-voice-intake"


@lru_cache
def get_settings() -> Settings:
    """Read the settings once, then reuse the same object."""
    return Settings()
