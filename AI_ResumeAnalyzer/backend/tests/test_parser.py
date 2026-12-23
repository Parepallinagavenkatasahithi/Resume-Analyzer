from app.nlp.parser import extract_skills, process_resume_file


SAMPLE_RESUME = """
Summary
Senior Software Engineer with 6 years of experience building scalable APIs.

Experience
- Reduced API latency by 35% and saved $20k annually using Python, FastAPI, PostgreSQL, and Docker.
- Built microservices with C++ and CI/CD pipelines.

Education
B.S. Computer Science

Skills
Python, FastAPI, PostgreSQL, Docker, C++, C#, Node.js, CI/CD
"""


def test_process_resume_is_deterministic():
    payload = SAMPLE_RESUME.encode("utf-8")
    first = process_resume_file(payload, "resume.txt")
    second = process_resume_file(payload, "resume.txt")
    assert first["overall_score"] == second["overall_score"]
    assert first["skills_found"] == second["skills_found"]


def test_extract_skills_handles_special_characters_and_boundaries():
    skills = extract_skills("Worked with C++, C#, Node.js, CI/CD, and JavaScript.")
    assert "C++" in skills
    assert "C#" in skills
    assert "Node.js" in skills
    assert "CI/CD" in skills
    assert "JavaScript" in skills
    assert "Java" not in skills


def test_process_resume_detects_sections_metrics_and_job_casing():
    result = process_resume_file(SAMPLE_RESUME.encode("utf-8"), "cv.txt")
    assert {"Summary", "Experience", "Education", "Skills"}.issubset(set(result["detected_sections"]))
    assert result["quantified_metrics_count"] >= 3
    assert result["top_jobs"][0]["title"] == "Backend Python Engineer"
    assert "SQL" not in result["top_jobs"][0]["matched_skills"]
    assert "FastAPI" in result["top_jobs"][0]["matched_skills"]


def test_process_resume_empty_text_scores_zero():
    result = process_resume_file(b"   ", "empty.txt")
    assert result["overall_score"] == 0
    assert result["skills_found"] == []
    assert len(result["recommendations"]) >= 1
