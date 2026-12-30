from app.resume.bullet_length_scorer import score_bullet_lengths


def test_score_bullet_lengths():
    bullets = [
        "Fixed bugs.",
        "Built resilient FastAPI microservices deployed on Kubernetes serving 20k requests per second reliably.",
        "word " * 35,
    ]
    res = score_bullet_lengths(bullets)
    assert res["total"] == 3
    assert res["optimal"] == 1
    assert res["too_short"] == 1
    assert res["too_long"] == 1
