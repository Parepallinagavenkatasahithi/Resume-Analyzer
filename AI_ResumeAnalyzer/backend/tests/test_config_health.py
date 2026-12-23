from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import app

client = TestClient(app)


def test_settings_cors_origins_parsing():
    cfg = Settings(ALLOWED_ORIGINS="https://app.example.com, http://localhost:3000 , ")
    assert cfg.cors_origins_list == ["https://app.example.com", "http://localhost:3000"]


def test_settings_cors_origins_fallback():
    cfg = Settings(ALLOWED_ORIGINS="   ")
    assert cfg.cors_origins_list == ["http://localhost:3000"]


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "running"}


def test_health_endpoint_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "database": "ok"}
