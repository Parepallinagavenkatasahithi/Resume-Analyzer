from contextvars import ContextVar
import re
import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

request_id_ctx: ContextVar[str] = ContextVar("request_id", default="-")
_SAFE_REQUEST_ID_RE = re.compile(r"^[A-Za-z0-9_.\-]{1,64}$")


def resolve_request_id(header_value: str | None) -> str:
    """Validate an incoming X-Request-ID header or generate a fresh UUID4 hex ID."""
    if header_value:
        cleaned = header_value.strip()
        if _SAFE_REQUEST_ID_RE.match(cleaned):
            return cleaned
    return uuid.uuid4().hex


class RequestIDMiddleware(BaseHTTPMiddleware):
    """Attach X-Request-ID and X-Process-Time-Ms headers and bind ContextVar."""

    async def dispatch(self, request: Request, call_next) -> Response:
        req_id = resolve_request_id(request.headers.get("X-Request-ID"))
        token = request_id_ctx.set(req_id)
        start = time.perf_counter()
        try:
            request.state.request_id = req_id
            response = await call_next(request)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            request_id_ctx.reset(token)

        response.headers["X-Request-ID"] = req_id
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.2f}"
        return response
