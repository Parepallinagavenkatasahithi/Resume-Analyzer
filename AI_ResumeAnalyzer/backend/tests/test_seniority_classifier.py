from app.resume.seniority_classifier import classify_seniority


def test_classify_seniority():
    assert classify_seniority("Staff Backend Engineer", 8)["level"] == "Staff/Lead"
    assert classify_seniority("Software Engineer Intern", 0.5)["level"] == "Junior/Entry"
    assert classify_seniority("Backend Developer", 3)["level"] == "Mid-Level"
    assert classify_seniority("Senior Data Scientist", 5)["level"] == "Senior"
