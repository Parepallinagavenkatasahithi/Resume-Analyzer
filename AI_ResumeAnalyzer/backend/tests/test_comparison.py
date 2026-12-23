from app.resume.comparison import compare_resume_analyses


def test_compare_resume_analyses_detects_improvement_and_skill_diff():
    v1 = {"overall_score": 68, "skills_found": ["Python", "SQL", "Flask"]}
    v2 = {"overall_score": 84, "skills_found": ["Python", "FastAPI", "Docker", "SQL"]}

    diff = compare_resume_analyses(v1, v2)
    assert diff["score_delta"] == 16.0
    assert diff["trend"] == "improved"
    assert diff["added_skills"] == ["Docker", "FastAPI"]
    assert diff["removed_skills"] == ["Flask"]
    assert diff["unchanged_skills"] == ["Python", "SQL"]


def test_compare_resume_analyses_unchanged_and_regression():
    v1 = {"score": 80, "skills_found": ["React"]}
    v2 = {"score": 72, "skills_found": ["React"]}
    diff = compare_resume_analyses(v1, v2)
    assert diff["score_delta"] == -8.0
    assert diff["trend"] == "regressed"
