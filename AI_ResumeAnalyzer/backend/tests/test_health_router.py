from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.health_router import get_health_db, health_router


class _OkSession:
    def execute(self, _stmt):
        return 1


class _BrokenSession:
    def execute(self, _stmt):
        raise RuntimeError("DB unreachable")


def test_liveness_and_readiness_probes():
    app = FastAPI()
    app.include_router(health_router)
    app.dependency_overrides[get_health_db] = lambda: _OkSession()

    client = TestClient(app)
    live = client.get("/health/live")
    assert live.status_code == 200
    assert live.json() == {"status": "alive"}

    ready = client.get("/health/ready")
    assert ready.status_code == 200
    assert ready.json() == {"status": "ready", "database": "ok"}

    app.dependency_overrides[get_health_db] = lambda: _BrokenSession()
    unhealthy = client.get("/health/ready")
    assert unhealthy.status_code == 503
    assert unhealthy.json() == {"status": "not_ready", "database": "error"}
