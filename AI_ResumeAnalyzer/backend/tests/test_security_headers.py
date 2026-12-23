from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.security_headers import SecurityHeadersMiddleware


def test_security_headers_middleware_applies_defaults_and_auth_cache_control():
    app = FastAPI()
    app.add_middleware(SecurityHeadersMiddleware, enable_hsts=True)

    @app.get("/api/ping")
    def ping():
        return {"ok": True}

    @app.get("/api/auth/me")
    def auth_me():
        return {"user": "ada"}

    client = TestClient(app)

    ping_res = client.get("/api/ping")
    assert ping_res.status_code == 200
    assert ping_res.headers["X-Content-Type-Options"] == "nosniff"
    assert ping_res.headers["X-Frame-Options"] == "DENY"
    assert ping_res.headers["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert "max-age=31536000" in ping_res.headers["Strict-Transport-Security"]
    assert "Cache-Control" not in ping_res.headers

    auth_res = client.get("/api/auth/me")
    assert auth_res.headers["Cache-Control"] == "no-store"
