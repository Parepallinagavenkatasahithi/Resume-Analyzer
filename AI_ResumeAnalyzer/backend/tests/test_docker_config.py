from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]


def test_backend_dockerfile_uses_non_root_user_and_healthcheck():
    content = (ROOT_DIR / "backend" / "Dockerfile").read_text(encoding="utf-8")
    assert "USER appuser" in content
    assert "HEALTHCHECK" in content
    assert "EXPOSE 8000" in content


def test_frontend_dockerfile_uses_npm_ci_and_node20():
    content = (ROOT_DIR / "frontend" / "Dockerfile").read_text(encoding="utf-8")
    assert "FROM node:20-alpine" in content
    assert "npm ci" in content
    assert "EXPOSE 3000" in content


def test_docker_compose_defines_healthcheck_and_service_dependency():
    content = (ROOT_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    assert "version:" not in content
    assert "healthcheck:" in content
    assert "condition: service_healthy" in content
    assert "VITE_API_URL" in content
