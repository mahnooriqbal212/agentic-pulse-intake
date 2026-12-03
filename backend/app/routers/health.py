"""Health check endpoint, used by Docker and the hosting platform to see if the API is running."""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def read_health() -> dict[str, str]:
    """Report that the API is running."""
    return {"status": "ok"}
