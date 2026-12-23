from collections import Counter
import json
from typing import Any, Dict, Iterable, List


def _parse_analysis_data(raw: Any) -> Dict[str, Any]:
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, str) and raw.strip():
        try:
            parsed = json.loads(raw)
            return parsed if isinstance(parsed, dict) else {}
        except json.JSONDecodeError:
            return {}
    return {}


def compute_resume_analytics(records: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """Compute score statistics and top skill frequencies across resume analyses."""
    items = list(records)
    if not items:
        return {
            "total_resumes": 0,
            "average_score": 0.0,
            "best_score": 0.0,
            "latest_score": None,
            "top_skills": [],
        }

    scores = [float(item.get("score", 0.0)) for item in items]
    skill_counts: Counter[str] = Counter()
    for item in items:
        data = _parse_analysis_data(item.get("analysis_data"))
        for skill in data.get("skills_found", []):
            if isinstance(skill, str) and skill.strip():
                skill_counts[skill.strip()] += 1

    top_skills: List[Dict[str, Any]] = [
        {"skill": skill, "count": count}
        for skill, count in skill_counts.most_common(10)
    ]
    return {
        "total_resumes": len(items),
        "average_score": round(sum(scores) / len(scores), 2),
        "best_score": round(max(scores), 2),
        "latest_score": round(scores[0], 2),
        "top_skills": top_skills,
    }
