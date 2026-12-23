from app.resume.keyword_density import analyze_keyword_density


def test_analyze_keyword_density_flags_stuffing():
    stuffed_resume = "Python Python Python Python Python Python FastAPI Docker"
    report = analyze_keyword_density(stuffed_resume, max_density_percent=10.0)
    assert report["is_balanced"] is False
    assert report["stuffed_keywords"][0]["term"] == "python"
    assert report["stuffed_keywords"][0]["count"] == 6


def test_analyze_keyword_density_accepts_balanced_and_empty():
    assert analyze_keyword_density("")["is_balanced"] is True
    balanced = "Built scalable microservices with FastAPI, PostgreSQL, Docker, Kubernetes, React, TypeScript, Redis, GraphQL, AWS, Terraform, Git, Linux, Nginx, Celery, Pytest, Alembic, Prometheus, Grafana, Kafka, Spark."
    report = analyze_keyword_density(balanced, max_density_percent=8.0)
    assert report["is_balanced"] is True
