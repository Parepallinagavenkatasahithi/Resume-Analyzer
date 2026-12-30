from app.nlp.language_parser import extract_languages


def test_extract_languages_with_levels():
    text = "Languages:\nEnglish (Native)\nSpanish - Conversational\nFrench"
    res = {r["language"]: r["proficiency"] for r in extract_languages(text)}
    assert res["English"] == "Native"
    assert res["Spanish"] == "Conversational"
    assert res["French"] == "Unspecified"
