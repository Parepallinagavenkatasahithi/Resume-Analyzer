from app.nlp.text_metrics import (
    compute_bullet_density,
    compute_readability_metrics,
    extract_action_verbs,
)


def test_extract_action_verbs_and_bullet_density():
    sample = (
        "Summary\n"
        "- Built distributed ETL pipelines and reduced runtime by 40%.\n"
        "- Led a team of 5 engineers and mentored junior developers.\n"
    )
    assert extract_action_verbs(sample) == ["built", "led", "mentored", "reduced"]
    assert compute_bullet_density(sample) == round(2 / 3, 3)
    assert compute_bullet_density("   \n  ") == 0.0


def test_compute_readability_metrics_empty_and_populated():
    empty = compute_readability_metrics("   ")
    assert empty["word_count"] == 0
    assert empty["action_verbs"] == []

    sample = "Architected FastAPI services. Implemented PostgreSQL indexing. Optimized CI pipelines."
    metrics = compute_readability_metrics(sample)
    assert metrics["word_count"] == 9
    assert metrics["sentence_count"] == 3
    assert metrics["avg_words_per_sentence"] == 3.0
    assert metrics["action_verbs"] == ["architected", "implemented", "optimized"]
    assert metrics["estimated_read_seconds"] >= 1
