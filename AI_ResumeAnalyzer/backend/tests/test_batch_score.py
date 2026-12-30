from app.api.batch_score import summarize_batch_scores


def test_summarize_batch_scores():
    res = summarize_batch_scores([{"id": "a", "score": 60}, {"id": "b", "score": 90}, {"id": "c", "score": 75}], pass_threshold=70)
    assert res["count"] == 3
    assert res["passed"] == 2
    assert res["average_score"] == 75.0
    assert res["ranked"][0]["id"] == "b"
