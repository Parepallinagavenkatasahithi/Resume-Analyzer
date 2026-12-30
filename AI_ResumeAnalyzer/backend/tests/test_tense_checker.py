from app.resume.tense_checker import check_tense_consistency


def test_tense_consistency():
    assert check_tense_consistency(["• Built API", "- Reduced latency"])["consistent"] is True
    mixed = check_tense_consistency(["Built API", "Leads weekly standups"])
    assert mixed["consistent"] is False
    assert mixed["past_count"] == 1 and mixed["present_count"] == 1
