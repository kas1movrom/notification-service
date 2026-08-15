
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from exceptions import ExternalServiceError
from logger import get_logger

logger = get_logger(__name__)


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        logger.warning(
            "HTTP error",
            extra={
                "status_code": exc.status_code,
                "detail": exc.detail,
                "url": str(request.url),
            }
        )
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        logger.error(
            "Validation error",
            extra={
                "url": str(request.url),
                "errors": exc.errors()
            }
        )
        return JSONResponse(
            status_code=400,
            content={"detail": "Invalid input data", "errors": exc.errors()}
        )

    @app.exception_handler(ExternalServiceError)
    async def external_service_error_handler(request: Request, exc: ExternalServiceError):
        logger.error(
            "External service error",
            extra={
                "url": str(request.url),
                "error": str(exc)
            }
        )
        return JSONResponse(
            status_code=503,
            content={"detail": "Service temporarily unavailable"}
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        extra = {"url": str(request.url), "error": str(exc)}
        logger.error("Unhandled exception", extra=extra, exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )