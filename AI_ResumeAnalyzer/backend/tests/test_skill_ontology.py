from app.nlp.skill_ontology import (
    SKILL_ONTOLOGY,
    find_skill_in_ontology,
    get_ontology_categories,
    score_skills_by_ontology,
)


def test_get_ontology_categories_non_empty():
    categories = get_ontology_categories()
    assert len(categories) == len(SKILL_ONTOLOGY)
    assert "Programming Languages" in categories


def test_find_skill_by_name_and_alias():
    by_name = find_skill_in_ontology("programming languages skill 1")
    assert by_name is not None
    assert by_name["name"] == "Programming Languages Skill 1"
    assert by_name["category"] == "Programming Languages"
    assert by_name["weight"] == 0.95

    by_alias = find_skill_in_ontology("Alias A1")
    assert by_alias is not None
    assert by_alias["name"] == "Programming Languages Skill 1"

    assert find_skill_in_ontology("   ") is None
    assert find_skill_in_ontology("unknown-skill-xyz") is None


def test_score_skills_by_ontology_deduplicates_name_and_alias():
    score = score_skills_by_ontology(
        ["Programming Languages Skill 1", "Alias A1", "Alias B1", "unknown"]
    )
    assert score == 0.95
