from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from app.core.metrics import MetricsMiddleware, MetricsRegistry


def test_metrics_middleware_tracks_requests_errors_and_latency():
    registry = MetricsRegistry()
    app = FastAPI()
    app.add_middleware(MetricsMiddleware, registry=registry)

    @app.get("/ok")
    def ok():
        return {"status": "ok"}

    @app.get("/items/{item_id}")
    def get_item(item_id: int):
        if item_id == 0:
            raise HTTPException(status_code=404, detail="Not found")
        return {"id": item_id}

    client = TestClient(app)
    assert client.get("/ok").status_code == 200
    assert client.get("/items/1").status_code == 200
    assert client.get("/items/0").status_code == 404

    snap = registry.snapshot()
    assert snap["total_requests"] == 3
    assert snap["total_errors"] == 1
    assert snap["routes"]["GET /ok"]["requests"] == 1
    assert snap["routes"]["GET /items/{item_id}"]["requests"] == 2
    assert snap["routes"]["GET /items/{item_id}"]["errors"] == 1
