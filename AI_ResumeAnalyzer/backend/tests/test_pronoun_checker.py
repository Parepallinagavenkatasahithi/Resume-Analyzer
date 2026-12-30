from app.resume.pronoun_checker import check_first_person_pronouns


def test_pronoun_checker():
    res = check_first_person_pronouns("I built my own pipeline and we shipped it.")
    assert res["has_pronouns"] is True
    assert res["total_count"] == 3
    clean = check_first_person_pronouns("Built ETL pipeline processing 1M events/day.")
    assert clean["has_pronouns"] is False
