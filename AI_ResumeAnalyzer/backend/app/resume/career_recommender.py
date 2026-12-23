from typing import Dict, Iterable, List

CAREER_TRACKS = [
    {
        "role": "Backend Python Engineer",
        "core_skills": ["Python", "FastAPI", "Django", "SQL", "PostgreSQL", "Docker"],
        "next_steps": ["Kubernetes", "Redis"],
    },
    {
        "role": "Frontend Engineer",
        "core_skills": ["JavaScript", "TypeScript", "React", "Vue", "Angular"],
        "next_steps": ["CI/CD", "Docker"],
    },
    {
        "role": "Data Scientist / ML Engineer",
        "core_skills": ["Python", "Machine Learning", "Pandas", "NumPy", "Scikit-Learn", "PyTorch"],
        "next_steps": ["TensorFlow", "SQL"],
    },
    {
        "role": "DevOps / Cloud Engineer",
        "core_skills": ["Docker", "Kubernetes", "AWS", "Azure", "GCP", "CI/CD"],
        "next_steps": ["Python", "Git"],
    },
]


def recommend_career_paths(
    skills: Iterable[str],
    top_k: int = 3,
) -> List[Dict[str, object]]:
    """Rank career tracks by skill overlap and surface missing next-step skills."""
    skill_set = {s.strip().lower() for s in skills if s.strip()}
    if not skill_set:
        return []

    ranked: List[Dict[str, object]] = []
    for track in CAREER_TRACKS:
        core = track["core_skills"]
        matched = [s for s in core if s.lower() in skill_set]
        if not matched:
            continue
        missing_core = [s for s in core if s.lower() not in skill_set]
        fit_percent = int(round((len(matched) / len(core)) * 100))
        suggested = [s for s in missing_core + track["next_steps"] if s.lower() not in skill_set]
        ranked.append({
            "role": track["role"],
            "fit_percent": fit_percent,
            "matched_skills": matched,
            "recommended_skills": suggested[:4],
        })

    ranked.sort(key=lambda item: (-int(item["fit_percent"]), str(item["role"])))
    return ranked[: max(1, top_k)]
