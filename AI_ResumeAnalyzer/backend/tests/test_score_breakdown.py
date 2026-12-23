from app.resume.score_breakdown import classify_ats_grade, compute_score_breakdown


def test_classify_ats_grade_thresholds():
    assert classify_ats_grade(90) == "Excellent"
    assert classify_ats_grade(72) == "Good"
    assert classify_ats_grade(55) == "Fair"
    assert classify_ats_grade(35) == "Needs Improvement"


def test_compute_score_breakdown_empty_and_strong():
    empty = compute_score_breakdown(skills_count=0, sections_count=0, metrics_count=0, word_count=0)
    assert empty["overall_score"] == 0
    assert empty["grade"] == "Needs Improvement"

    strong = compute_score_breakdown(skills_count=8, sections_count=5, metrics_count=4, word_count=450)
    assert strong["overall_score"] == 100
    assert strong["grade"] == "Excellent"
    assert strong["components"] == {"skills": 100, "sections": 100, "impact": 100, "length": 100}
