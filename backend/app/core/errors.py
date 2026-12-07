"""Standardized, non-sensitive HTTP error responses."""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger(__name__)


def _error_response(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"error": {"code": code, "message": message}},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register public error handlers that do not return exception internals."""

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(
        request: Request,  # noqa: ARG001
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        return _error_response(
            exc.status_code,
            "http_error",
            "The request could not be completed.",
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request,  # noqa: ARG001
        exc: RequestValidationError,  # noqa: ARG001
    ) -> JSONResponse:
        return _error_response(
            422,
            "validation_error",
            "Request validation failed.",
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(
        request: Request,  # noqa: ARG001
        exc: Exception,
    ) -> JSONResponse:
        logger.error(
            "Unhandled server error",
            extra={"error_type": type(exc).__name__},
        )
        return _error_response(
            500,
            "internal_error",
            "An unexpected error occurred.",
        )
