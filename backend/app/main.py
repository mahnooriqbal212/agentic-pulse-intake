"""Entry point of the backend API."""

from fastapi import FastAPI

app = FastAPI(title="Clinic Voice Intake API")


@app.get("/health")
def read_health() -> dict[str, str]:
    """Tell Docker (and Render later) that the API is running."""
    return {"status": "ok"}
