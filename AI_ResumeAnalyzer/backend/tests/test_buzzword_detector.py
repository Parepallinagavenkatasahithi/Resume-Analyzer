from app.resume.buzzword_detector import detect_buzzwords


def test_detect_buzzwords():
    hits = detect_buzzwords("Detail-oriented rockstar who thrives on synergy.")
    phrases = {h["phrase"] for h in hits}
    assert {"detail-oriented", "rockstar", "synergy"} == phrases
    assert detect_buzzwords("Reduced API latency by 42% using Redis caching.") == []
