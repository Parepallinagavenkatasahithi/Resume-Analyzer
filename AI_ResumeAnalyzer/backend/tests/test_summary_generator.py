from app.resume.summary_generator import generate_executive_summary


def test_generate_executive_summary():
    out = generate_executive_summary("Backend Engineer", 5, ["Python", "FastAPI", "PostgreSQL", "Docker", "Redis"])
    assert "Backend Engineer" in out
    assert "5+ years" in out
    assert "Python, FastAPI, PostgreSQL, Docker" in out
