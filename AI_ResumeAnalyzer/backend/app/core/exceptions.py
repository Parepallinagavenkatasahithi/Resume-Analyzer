from typing import Any, Dict

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def build_error_payload(
    code: str,
    message: str,
    details: Any = None,
    request_id: str | None = None,
) -> Dict[str, Any]:
    """Construct a consistent JSON error response envelope."""
    payload: Dict[str, Any] = {
        "error": {
            "code": code,
            "message": message,
        }
    }
    if details is not None:
        payload["error"]["details"] = details
    if request_id:
        payload["error"]["request_id"] = request_id
    return payload


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """Render HTTPException errors using the unified error envelope."""
    req_id = getattr(request.state, "request_id", None)
    detail = exc.detail if isinstance(exc.detail, str) else "Request failed"
    return JSONResponse(
        status_code=exc.status_code,
        content=build_error_payload(
            code=f"HTTP_{exc.status_code}",
            message=detail,
            details=None if isinstance(exc.detail, str) else exc.detail,
            request_id=req_id,
        ),
        headers=exc.headers,
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """Render Pydantic request validation errors using the unified error envelope."""
    req_id = getattr(request.state, "request_id", None)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=build_error_payload(
            code="VALIDATION_ERROR",
            message="Invalid request payload.",
            details=exc.errors(),
            request_id=req_id,
        ),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register unified exception handlers on a FastAPI application."""
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
