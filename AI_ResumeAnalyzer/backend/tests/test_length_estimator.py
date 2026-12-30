from app.resume.length_estimator import estimate_resume_length


def test_estimate_resume_length():
    optimal = estimate_resume_length("word " * 500, seniority="mid")
    assert optimal["status"] == "optimal"
    short = estimate_resume_length("word " * 50, seniority="senior")
    assert short["status"] == "too_short"
    long_r = estimate_resume_length("word " * 1200, seniority="entry")
    assert long_r["status"] == "too_long"
