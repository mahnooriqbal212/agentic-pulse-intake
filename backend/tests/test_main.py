"""Tests for the main app: health check, CORS and docs page."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from tests.conftest import FAKE_ENV

FRONTEND = FAKE_ENV["FRONTEND_ORIGIN"]


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def ask_cors_permission(client: TestClient, origin: str):
    """Send the browser's 'may this website call you?' question (a preflight request)."""
    return client.options(
        "/health", headers={"Origin": origin, "Access-Control-Request-Method": "GET"}
    )


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_cors_allows_the_frontend(client):
    response = ask_cors_permission(client, FRONTEND)
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == FRONTEND


def test_cors_refuses_other_websites(client):
    response = ask_cors_permission(client, "https://other-site.test")
    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_docs_page_uses_dark_theme(client):
    response = client.get("/docs")
    assert response.status_code == 200
    assert '<html class="dark-mode">' in response.text
