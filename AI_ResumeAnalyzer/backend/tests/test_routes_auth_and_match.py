from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.routes import MAX_UPLOAD_BYTES, get_db
from app.main import app
from app.models.database import Base


def _build_test_client():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


def _register_and_login(client: TestClient, email: str = "dev@example.com") -> str:
    reg = client.post(
        "/api/auth/register",
        json={"name": "Dev User", "email": email, "password": "strongpassword1"},
    )
    assert reg.status_code == 201
    login = client.post(
        "/api/auth/login",
        data={"username": f"  {email.upper()} ", "password": "strongpassword1"},
    )
    assert login.status_code == 200
    return login.json()["access_token"]


def test_register_rejects_short_password_and_invalid_email():
    client = _build_test_client()
    try:
        bad_pwd = client.post(
            "/api/auth/register",
            json={"name": "Test", "email": "user@example.com", "password": "123"},
        )
        assert bad_pwd.status_code == 422

        bad_email = client.post(
            "/api/auth/register",
            json={"name": "Test", "email": "not-an-email", "password": "strongpassword1"},
        )
        assert bad_email.status_code == 422
    finally:
        app.dependency_overrides.clear()


def test_upload_validation_and_dynamic_job_match():
    client = _build_test_client()
    try:
        token = _register_and_login(client)
        headers = {"Authorization": f"Bearer {token}"}

        empty = client.post(
            "/api/analyze-resume",
            headers=headers,
            files={"file": ("empty.txt", b"", "text/plain")},
        )
        assert empty.status_code == 400

        oversize = client.post(
            "/api/analyze-resume",
            headers=headers,
            files={"file": ("big.txt", b"a" * (MAX_UPLOAD_BYTES + 1), "text/plain")},
        )
        assert oversize.status_code == 413

        valid = client.post(
            "/api/analyze-resume",
            headers=headers,
            files={"file": ("resume.txt", b"Experienced in Python, FastAPI, Docker, SQL.", "text/plain")},
        )
        assert valid.status_code == 200

        match = client.post(
            "/api/match-job",
            headers=headers,
            json={"job_description": "Seeking engineer with Python, FastAPI, and Kubernetes."},
        )
        assert match.status_code == 200
        body = match.json()
        assert body["matched_keywords"] == ["Python", "FastAPI"]
        assert body["missing_keywords"] == ["Kubernetes"]
        assert body["match_score"] == 66

        history = client.get("/api/history?limit=1&offset=0", headers=headers)
        assert history.status_code == 200
        assert len(history.json()) == 1
    finally:
        app.dependency_overrides.clear()
