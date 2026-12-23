import re
from typing import Dict, List, Optional

from app.nlp.parser import REAL_SKILLS

_SKILL_PATTERNS = {
    skill: re.compile(rf"(?<![A-Za-z0-9_]){re.escape(skill.lower())}(?![A-Za-z0-9_])")
    for skill in REAL_SKILLS
}
_MIN_YEARS_RE = re.compile(r"\b(\d{1,2})\+?\s*(?:years?|yrs?)\s+(?:of\s+)?experience\b", re.IGNORECASE)
_SENIORITY_RULES = [
    ("Principal / Staff", re.compile(r"\b(?:principal|staff|architect)\b", re.IGNORECASE)),
    ("Senior", re.compile(r"\b(?:senior|sr\.?|lead)\b", re.IGNORECASE)),
    ("Mid-Level", re.compile(r"\b(?:mid[\s-]?level|intermediate)\b", re.IGNORECASE)),
    ("Entry / Junior", re.compile(r"\b(?:junior|jr\.?|entry[\s-]?level|intern|new\s+grad)\b", re.IGNORECASE)),
]


def detect_job_seniority(text: str) -> str:
    """Infer target seniority tier from a job description."""
    for label, pattern in _SENIORITY_RULES:
        if pattern.search(text):
            return label
    return "Unspecified"


def parse_job_description(text: str) -> Dict[str, object]:
    """Extract required skills, seniority level, remote flag, and minimum years."""
    lowered = text.lower()
    skills: List[str] = [
        skill for skill, pattern in _SKILL_PATTERNS.items() if pattern.search(lowered)
    ]
    years_matches = [int(y) for y in _MIN_YEARS_RE.findall(text) if int(y) <= 30]
    min_years: Optional[int] = min(years_matches) if years_matches else None

    return {
        "seniority": detect_job_seniority(text),
        "min_years_experience": min_years,
        "remote_friendly": bool(re.search(r"\b(?:remote|hybrid|work from home)\b", lowered)),
        "skills": skills,
    }
