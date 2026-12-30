from app.resume.gap_detector import detect_employment_gaps


def test_detect_employment_gaps():
    gaps = detect_employment_gaps([("2020-01", "2021-06"), ("2022-01", "2024-01")], min_gap_months=3)
    assert len(gaps) == 1
    assert gaps[0] == {"from": "2021-06", "to": "2022-01", "months": 7}
    assert detect_employment_gaps([("2020-01", "2022-06"), ("2022-07", "2024-01")], min_gap_months=3) == []
