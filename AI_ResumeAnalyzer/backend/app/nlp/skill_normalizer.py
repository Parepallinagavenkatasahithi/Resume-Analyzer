from typing import Iterable, List

SKILL_SYNONYMS = {
    "py": "Python",
    "python3": "Python",
    "js": "JavaScript",
    "ecmascript": "JavaScript",
    "ts": "TypeScript",
    "reactjs": "React",
    "react.js": "React",
    "nodejs": "Node.js",
    "node": "Node.js",
    "postgres": "PostgreSQL",
    "psql": "PostgreSQL",
    "k8s": "Kubernetes",
    "ml": "Machine Learning",
    "scikit learn": "Scikit-Learn",
    "sklearn": "Scikit-Learn",
    "cpp": "C++",
    "csharp": "C#",
    "cicd": "CI/CD",
}


def normalize_skill(skill: str) -> str:
    """Normalize a technical skill alias to its canonical display name."""
    cleaned = " ".join(skill.strip().split())
    if not cleaned:
        return ""
    lowered = cleaned.lower()
    return SKILL_SYNONYMS.get(lowered, cleaned)


def deduplicate_skills(skills: Iterable[str]) -> List[str]:
    """Canonicalize and deduplicate skills while preserving first-seen order."""
    seen: set[str] = set()
    result: List[str] = []
    for raw in skills:
        canonical = normalize_skill(raw)
        if not canonical:
            continue
        key = canonical.lower()
        if key not in seen:
            seen.add(key)
            result.append(canonical)
    return result
