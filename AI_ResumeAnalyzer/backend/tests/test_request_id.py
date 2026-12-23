from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

from app.core.request_id import RequestIDMiddleware, request_id_ctx, resolve_request_id


def test_resolve_request_id_validates_or_generates():
    assert resolve_request_id("req-123_abc") == "req-123_abc"
    generated = resolve_request_id("bad\nheader")
    assert len(generated) == 32


def test_request_id_middleware_propagates_and_measures_timing():
    app = FastAPI()
    app.add_middleware(RequestIDMiddleware)

    @app.get("/trace")
    def trace(request: Request):
        return {
            "state_id": request.state.request_id,
            "ctx_id": request_id_ctx.get(),
        }

    client = TestClient(app)

    res = client.get("/trace", headers={"X-Request-ID": "trace-42"})
    assert res.status_code == 200
    assert res.json() == {"state_id": "trace-42", "ctx_id": "trace-42"}
    assert res.headers["X-Request-ID"] == "trace-42"
    assert float(res.headers["X-Process-Time-Ms"]) >= 0.0
    assert request_id_ctx.get() == "-"
