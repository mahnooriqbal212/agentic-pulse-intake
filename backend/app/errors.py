"""Our own error types. Raise one anywhere, and step 1.4's handler turns it into a safe JSON reply.

Every error reply has the same shape:
    {"error": {"code": "not_found", "message": "Patient not found."}}
"""

from http import HTTPStatus


class AppError(Exception):
    """Base class for every expected error in the app."""

    status_code: int = HTTPStatus.INTERNAL_SERVER_ERROR
    code: str = "internal_error"
    message: str = "Something went wrong. Please try again."

    def __init__(self, message: str | None = None) -> None:
        """Use the given message, or the class's default one."""
        self.message = message or self.message
        super().__init__(self.message)

    def to_dict(self) -> dict[str, dict[str, str]]:
        """Build the JSON body sent to the user."""
        return {"error": {"code": self.code, "message": self.message}}


class BadRequestError(AppError):
    """The request makes no sense, for example an end date before the start date."""

    status_code = HTTPStatus.BAD_REQUEST
    code = "bad_request"
    message = "The request is not valid."


class UnauthorizedError(AppError):
    """We do not know who you are: missing, wrong or expired login."""

    status_code = HTTPStatus.UNAUTHORIZED
    code = "unauthorized"
    message = "Please log in again."


class ForbiddenError(AppError):
    """We know who you are, but you may not do this."""

    status_code = HTTPStatus.FORBIDDEN
    code = "forbidden"
    message = "You do not have permission to do this."


class NotFoundError(AppError):
    """The thing you asked for does not exist (or you may not know it exists)."""

    status_code = HTTPStatus.NOT_FOUND
    code = "not_found"
    message = "We could not find what you asked for."


class ConflictError(AppError):
    """The request clashes with existing data, for example an email that is already used."""

    status_code = HTTPStatus.CONFLICT
    code = "conflict"
    message = "This clashes with existing data."


class TooManyRequestsError(AppError):
    """Too many tries in a short time (rate limit or login lock)."""

    status_code = HTTPStatus.TOO_MANY_REQUESTS
    code = "too_many_requests"
    message = "Too many attempts. Please wait a little and try again."


class ServiceUnavailableError(AppError):
    """An outside service (database, Redis, Groq, OpenAI, Pinecone) is down or too slow."""

    status_code = HTTPStatus.SERVICE_UNAVAILABLE
    code = "service_unavailable"
    message = "This service is busy right now. Please try again in a moment."
