from app.nlp.weak_verb_replacer import suggest_stronger_verbs


def test_suggest_stronger_verbs():
    hits = suggest_stronger_verbs(["Responsible for billing API", "Engineered search service"])
    assert len(hits) == 1
    assert hits[0]["weak_phrase"] == "responsible for"
    assert "Owned" in hits[0]["alternatives"]
