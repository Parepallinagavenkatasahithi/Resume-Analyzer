from app.nlp.keyword_gap import (
    analyze_keyword_gap,
    compute_tf_cosine_similarity,
    tokenize_keywords,
)


def test_tokenize_and_cosine_similarity():
    assert "python" in tokenize_keywords("We use Python and FastAPI.")
    assert "and" not in tokenize_keywords("We use Python and FastAPI.")

    identical = compute_tf_cosine_similarity("Python FastAPI Docker", "Python FastAPI Docker")
    assert identical == 1.0
    assert compute_tf_cosine_similarity("", "Python") == 0.0


def test_analyze_keyword_gap_with_priority_terms_and_auto_top_terms():
    resume = "Built scalable Python and FastAPI services deployed on Docker."
    jd = "Looking for Python FastAPI Kubernetes AWS engineer."

    report = analyze_keyword_gap(
        resume,
        jd,
        priority_terms=["Python", "FastAPI", "Kubernetes", "AWS"],
    )
    assert report["matched_terms"] == ["python", "fastapi"]
    assert report["missing_terms"] == ["kubernetes", "aws"]
    assert report["coverage_percent"] == 50.0
    assert 0.0 < report["cosine_similarity"] < 1.0
