from typing import Dict, List

SKILL_CLUSTERS: Dict[str, set[str]] = {
    "backend": {"python", "java", "go", "node.js", "fastapi", "django", "flask", "spring", "sql", "postgresql"},
    "frontend": {"react", "typescript", "javascript", "vue", "angular", "html", "css", "tailwind", "vite"},
    "cloud_devops": {"aws", "gcp", "azure", "docker", "kubernetes", "terraform", "ci/cd", "linux", "nginx"},
    "data_ml": {"pandas", "numpy", "scikit-learn", "pytorch", "tensorflow", "spark", "airflow", "nlp"},
    "security": {"oauth", "jwt", "owasp", "rbac", "iam", "tls", "penetration testing"},
}


def cluster_skills(skills: List[str]) -> Dict[str, List[str]]:
    """Group extracted skills into standardized engineering domain clusters."""
    grouped: Dict[str, List[str]] = {k: [] for k in SKILL_CLUSTERS}
    grouped["other"] = []
    for skill in skills:
        low = skill.strip().lower()
        if not low:
            continue
        placed = False
        for domain, vocab in SKILL_CLUSTERS.items():
            if low in vocab:
                grouped[domain].append(skill.strip())
                placed = True
                break
        if not placed:
            grouped["other"].append(skill.strip())
    return {k: v for k, v in grouped.items() if v}
