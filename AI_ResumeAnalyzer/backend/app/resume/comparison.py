from typing import Any, Dict, List


def compare_resume_analyses(
    baseline: Dict[str, Any],
    candidate: Dict[str, Any],
) -> Dict[str, Any]:
    """Compare two resume analysis snapshots for score delta and skill changes."""
    base_score = float(baseline.get("overall_score", baseline.get("score", 0.0)))
    cand_score = float(candidate.get("overall_score", candidate.get("score", 0.0)))

    base_skills = {s.lower(): s for s in baseline.get("skills_found", []) if isinstance(s, str)}
    cand_skills = {s.lower(): s for s in candidate.get("skills_found", []) if isinstance(s, str)}

    added = sorted(cand_skills[k] for k in cand_skills.keys() - base_skills.keys())
    removed = sorted(base_skills[k] for k in base_skills.keys() - cand_skills.keys())
    unchanged = sorted(cand_skills[k] for k in cand_skills.keys() & base_skills.keys())

    score_delta = round(cand_score - base_score, 2)
    trend = "improved" if score_delta > 0 else "regressed" if score_delta < 0 else "unchanged"

    return {
        "score_delta": score_delta,
        "trend": trend,
        "added_skills": added,
        "removed_skills": removed,
        "unchanged_skills": unchanged,
    }
