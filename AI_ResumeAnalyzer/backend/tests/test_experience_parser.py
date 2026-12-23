from app.nlp.experience_parser import estimate_years_experience, extract_experience_ranges


def test_extract_experience_ranges_merges_overlaps():
    text = (
        "Senior Engineer (2021 - Present)\n"
        "Software Engineer (2019 - 2022)\n"
        "Intern (2017 - 2018)"
    )
    ranges = extract_experience_ranges(text, current_year=2026)
    assert ranges == [(2017, 2018), (2019, 2026)]
    assert estimate_years_experience(text, current_year=2026) == 8


def test_estimate_years_experience_falls_back_to_explicit_mentions():
    text = "Over 6+ years building distributed Python backends."
    assert estimate_years_experience(text, current_year=2026) == 6
    assert estimate_years_experience("No experience details.", current_year=2026) == 0
