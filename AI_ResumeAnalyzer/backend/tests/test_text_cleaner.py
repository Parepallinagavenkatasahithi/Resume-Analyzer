from app.nlp.text_cleaner import clean_resume_text


def test_clean_resume_text():
    raw = "Built\u00a0a\t\tfast   API\n\n\nfor the team"
    assert clean_resume_text(raw) == "Built a fast API\n\nfor the team"
    assert clean_resume_text("Built a fast API for the team", remove_stopwords=True) == "Built fast API team"
