from app.core.password_policy import evaluate_password_strength


def test_password_policy_rejects_weak_and_email_similar_passwords():
    short = evaluate_password_strength("abc1")
    assert short["valid"] is False
    assert any("at least 8" in msg for msg in short["issues"])

    common = evaluate_password_strength("password123")
    assert common["valid"] is False
    assert any("too common" in msg for msg in common["issues"])

    similar = evaluate_password_strength("MyAlice2026!", email="alice@example.com")
    assert similar["valid"] is False
    assert any("email username" in msg for msg in similar["issues"])


def test_password_policy_accepts_strong_password():
    strong = evaluate_password_strength("CorrectHorse99!", email="bob@example.com")
    assert strong["valid"] is True
    assert strong["issues"] == []
    assert strong["strength_score"] == 5
