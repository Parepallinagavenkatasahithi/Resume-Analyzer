from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.jobs_router import jobs_router


def test_jobs_catalog_and_recommend_endpoints():
    app = FastAPI()
    app.include_router(jobs_router, prefix="/api")
    client = TestClient(app)

    all_jobs = client.get("/api/jobs/catalog")
    assert all_jobs.status_code == 200
    assert all_jobs.json()["total"] == 5

    python_jobs = client.get("/api/jobs/catalog?skill=Python")
    assert python_jobs.status_code == 200
    assert python_jobs.json()["total"] == 3

    rec = client.post(
        "/api/jobs/recommend",
        json={"skills": ["Python", "FastAPI", "Django", "SQL", "PostgreSQL", "Docker"], "limit": 2},
    )
    assert rec.status_code == 200
    top = rec.json()["recommendations"][0]
    assert top["title"] == "Backend Python Engineer"
    assert top["match_score"] == 100
