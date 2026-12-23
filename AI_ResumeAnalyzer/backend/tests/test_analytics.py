from app.resume.analytics import compute_resume_analytics


def test_compute_resume_analytics_empty():
    assert compute_resume_analytics([]) == {
        "total_resumes": 0,
        "average_score": 0.0,
        "best_score": 0.0,
        "latest_score": None,
        "top_skills": [],
    }


def test_compute_resume_analytics_aggregates_scores_and_skills():
    records = [
        {"score": 85.0, "analysis_data": {"skills_found": ["Python", "FastAPI"]}},
        {"score": 75.0, "analysis_data": '{"skills_found": ["Python", "Docker"]}'},
    ]
    summary = compute_resume_analytics(records)
    assert summary["total_resumes"] == 2
    assert summary["average_score"] == 80.0
    assert summary["best_score"] == 85.0
    assert summary["latest_score"] == 85.0
    assert summary["top_skills"][0] == {"skill": "Python", "count": 2}
