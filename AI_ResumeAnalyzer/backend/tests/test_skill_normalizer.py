from app.nlp.skill_normalizer import deduplicate_skills, normalize_skill


def test_normalize_skill_maps_common_aliases():
    assert normalize_skill("  k8s ") == "Kubernetes"
    assert normalize_skill("JS") == "JavaScript"
    assert normalize_skill("postgres") == "PostgreSQL"
    assert normalize_skill("ReactJS") == "React"
    assert normalize_skill("   ") == ""


def test_deduplicate_skills_preserves_order_and_merges_aliases():
    skills = ["js", "JavaScript", "k8s", "Kubernetes", "Python", "py", "  "]
    assert deduplicate_skills(skills) == ["JavaScript", "Kubernetes", "Python"]
