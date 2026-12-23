from collections import defaultdict
from threading import Lock
import time
from typing import Dict

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


class MetricsRegistry:
    """Thread-safe in-memory request counter and latency tracker."""

    def __init__(self):
        self._lock = Lock()
        self._counts: Dict[str, int] = defaultdict(int)
        self._errors: Dict[str, int] = defaultdict(int)
        self._latency_ms_sum: Dict[str, float] = defaultdict(float)

    def record(self, method: str, path: str, status_code: int, latency_ms: float) -> None:
        key = f"{method.upper()} {path}"
        with self._lock:
            self._counts[key] += 1
            if status_code >= 400:
                self._errors[key] += 1
            self._latency_ms_sum[key] += max(0.0, latency_ms)

    def snapshot(self) -> Dict[str, object]:
        with self._lock:
            routes = {}
            total_requests = 0
            total_errors = 0
            for key, count in sorted(self._counts.items()):
                err_count = self._errors.get(key, 0)
                total_requests += count
                total_errors += err_count
                routes[key] = {
                    "requests": count,
                    "errors": err_count,
                    "avg_latency_ms": round(self._latency_ms_sum[key] / count, 2),
                }
            return {
                "total_requests": total_requests,
                "total_errors": total_errors,
                "routes": routes,
            }


class MetricsMiddleware(BaseHTTPMiddleware):
    """Collect request count, error count, and latency metrics per route."""

    def __init__(self, app, registry: MetricsRegistry):
        super().__init__(app)
        self.registry = registry

    async def dispatch(self, request: Request, call_next) -> Response:
        start = time.perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            route = request.scope.get("route")
            path = getattr(route, "path", request.url.path)
            self.registry.record(request.method, path, status_code, elapsed_ms)
