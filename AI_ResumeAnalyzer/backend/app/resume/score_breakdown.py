from typing import Dict


def classify_ats_grade(score: int) -> str:
    """Map a 0-100 ATS score to a human-readable quality tier."""
    if score >= 85:
        return "Excellent"
    if score >= 70:
        return "Good"
    if score >= 50:
        return "Fair"
    return "Needs Improvement"


def compute_score_breakdown(
    skills_count: int,
    sections_count: int,
    metrics_count: int,
    word_count: int,
) -> Dict[str, object]:
    """Compute weighted sub-scores and overall score for resume diagnostics."""
    if word_count <= 0:
        return {
            "overall_score": 0,
            "grade": classify_ats_grade(0),
            "components": {
                "skills": 0,
                "sections": 0,
                "impact": 0,
                "length": 0,
            },
        }

    skills_pts = min(45, max(0, skills_count) * 6)
    sections_pts = min(25, max(0, sections_count) * 5)
    impact_pts = min(20, max(0, metrics_count) * 5)
    length_pts = 10 if 150 <= word_count <= 1200 else 5

    overall = min(100, skills_pts + sections_pts + impact_pts + length_pts)
    return {
        "overall_score": overall,
        "grade": classify_ats_grade(overall),
        "components": {
            "skills": round((skills_pts / 45) * 100),
            "sections": round((sections_pts / 25) * 100),
            "impact": round((impact_pts / 20) * 100),
            "length": round((length_pts / 10) * 100),
        },
    }
