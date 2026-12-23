from app.resume.ats_rules import ATS_RULES, evaluate_ats_rules, get_ats_rules_by_category


def test_get_ats_rules_by_category():
    formatting = get_ats_rules_by_category("Formatting")
    assert len(formatting) == len(ATS_RULES)
    assert get_ats_rules_by_category("NonExistent") == []


def test_evaluate_ats_rules_well_structured_resume():
    resume = (
        "Jane Doe | jane.doe@example.com | +1 555-234-5678\n\n"
        "Experience\n"
        "- Built backend microservices in Python and FastAPI serving 50k daily users.\n"
        "- Reduced query latency by 40% across PostgreSQL read replicas.\n\n"
        "Education\n"
        "- B.S. in Computer Science\n\n"
        "Skills\n"
        "- Python, FastAPI, PostgreSQL, Docker, Kubernetes, CI/CD, Git\n"
        + (" ".join(["scalable"] * 90))
    )
    report = evaluate_ats_rules(resume)
    assert report["ats_score"] == 100
    assert report["violations"] == []
    assert "ATS_CORE_SECTIONS" in report["passed_checks"]


def test_evaluate_ats_rules_empty_and_incomplete_resume():
    empty_report = evaluate_ats_rules("   ")
    assert empty_report["ats_score"] == 0
    assert empty_report["violations"][0]["rule_id"] == "ATS_EMPTY"

    weak_report = evaluate_ats_rules("Just a short paragraph without headers or contact.")
    assert weak_report["ats_score"] < 100
    rule_ids = {v["rule_id"] for v in weak_report["violations"]}
    assert {"ATS_CONTACT_EMAIL", "ATS_CORE_SECTIONS", "ATS_BULLET_LISTS"}.issubset(rule_ids)
