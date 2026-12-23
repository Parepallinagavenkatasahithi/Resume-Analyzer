from app.nlp.job_parser import detect_job_seniority, parse_job_description


def test_parse_job_description_extracts_seniority_years_remote_and_skills():
    jd = (
        "Senior Backend Engineer (Remote)\n"
        "We require 5+ years of experience with Python, FastAPI, PostgreSQL, and Docker."
    )
    parsed = parse_job_description(jd)
    assert parsed["seniority"] == "Senior"
    assert parsed["min_years_experience"] == 5
    assert parsed["remote_friendly"] is True
    assert parsed["skills"] == ["Python", "FastAPI", "PostgreSQL", "Docker"]


def test_detect_job_seniority_handles_junior_and_unspecified():
    assert detect_job_seniority("Junior Frontend Developer") == "Entry / Junior"
    assert detect_job_seniority("Software Engineer") == "Unspecified"
