from app.nlp.links_extractor import extract_profile_links


def test_extract_profile_links_categorized():
    text = "See https://github.com/alice, https://www.linkedin.com/in/alice and https://alice.dev."
    res = extract_profile_links(text)
    assert res["github"] == ["https://github.com/alice"]
    assert res["linkedin"] == ["https://www.linkedin.com/in/alice"]
    assert res["portfolio"] == ["https://alice.dev"]
