from app.nlp.achievement_detector import extract_bullet_lines, score_achievements


def test_extract_bullet_lines_and_score_achievements():
    resume = (
        "Experience\n"
        "- Reduced API p95 latency by 42% across 120,000 daily requests.\n"
        "- Saved $50k annually by rightsizing cloud nodes.\n"
        "- Collaborated with product managers on roadmap planning.\n"
    )
    bullets = extract_bullet_lines(resume)
    assert len(bullets) == 3

    report = score_achievements(resume)
    assert report["total_bullets"] == 3
    assert len(report["quantified_bullets"]) == 2
    assert len(report["unquantified_bullets"]) == 1
    assert report["impact_ratio"] == round(2 / 3, 3)


def test_score_achievements_handles_no_bullets():
    empty = score_achievements("Plain paragraph with no bullet points.")
    assert empty == {
        "total_bullets": 0,
        "quantified_bullets": [],
        "unquantified_bullets": [],
        "impact_ratio": 0.0,
    }
