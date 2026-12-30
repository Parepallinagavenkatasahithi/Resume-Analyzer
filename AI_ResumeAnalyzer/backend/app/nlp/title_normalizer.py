import re

ROLE_FAMILIES = [
    ("Software Engineer", r"\b(swe|sde|software\s+(?:dev|developer|engineer)|full[- ]stack|backend|frontend)\b"),
    ("Data Scientist", r"\b(data\s+scientist|ml\s+engineer|machine\s+learning\s+engineer|ai\s+engineer)\b"),
    ("Data Analyst", r"\b(data\s+analyst|bi\s+analyst|business\s+intelligence)\b"),
    ("DevOps Engineer", r"\b(devops|sre|site\s+reliability|platform\s+engineer|cloud\s+engineer)\b"),
    ("Product Manager", r"\b(product\s+manager|pm|product\s+owner)\b"),
]


def normalize_job_title(title: str) -> str:
    """Map variant job titles to canonical role families."""
    low = (title or "").strip().lower()
    if not low:
        return "Unknown"
    for canonical, pat in ROLE_FAMILIES:
        if re.search(pat, low):
            return canonical
    return title.strip().title()
