from app.resume.salary_estimator import estimate_salary_band


def test_estimate_salary_band():
    band = estimate_salary_band("Senior", role_multiplier=1.1)
    assert band["min"] < band["max"]
    assert band["currency"] == "USD"
    assert "Indicative" in band["disclaimer"]
