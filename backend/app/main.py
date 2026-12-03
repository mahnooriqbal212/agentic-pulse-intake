"""Entry point of the backend API."""

from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse

from app.config import get_settings
from app.errors import register_error_handlers

# Load settings now, so a missing one stops the app at startup and not in the middle of a request
get_settings()

# docs_url=None turns off the default light docs page, so we can serve a dark one below
app = FastAPI(title="Clinic Voice Intake API", docs_url=None)
register_error_handlers(app)


@app.get("/docs", include_in_schema=False)
def show_dark_docs() -> HTMLResponse:
    """Show the API docs page using Swagger UI's built-in dark theme."""
    page = get_swagger_ui_html(openapi_url=app.openapi_url, title=app.title)
    dark_html = page.body.decode().replace("<html>", '<html class="dark-mode">', 1)
    return HTMLResponse(dark_html)


@app.get("/health")
def read_health() -> dict[str, str]:
    """Report that the API is running, for health checks."""
    return {"status": "ok"}
