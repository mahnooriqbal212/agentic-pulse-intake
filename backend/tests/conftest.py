"""Shared test setup. Tests run with fake settings only, never the real environment values."""

import os

import pytest

from app.config import Settings, get_settings

FAKE_ENV = {
    "APP_ENV": "development",
    "FRONTEND_ORIGIN": "http://frontend.test",
    "JWT_SECRET": "fake-jwt-secret-for-tests-0123456789abcdef",
    "JWT_EXPIRE_MINUTES": "15",
    "ENCRYPTION_KEY": "fake-encryption-key-for-tests",
    "DATABASE_URL": "postgresql+psycopg://fake:fake@db.test:5432/fake",
    "REDIS_URL": "redis://:fake@redis.test:6379/0",
}


def use_only_fake_settings() -> None:
    """Remove every real app setting from this test process, then add the fake ones."""
    for field_name in Settings.model_fields:
        os.environ.pop(field_name.upper(), None)
    os.environ.update(FAKE_ENV)


# Runs before any test imports app.main, so the app is built with fake settings
use_only_fake_settings()


@pytest.fixture(autouse=True)
def fresh_settings():
    """Make every test read the settings again, so changes in one test never leak into another."""
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
