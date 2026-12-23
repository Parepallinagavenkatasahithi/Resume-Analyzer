import re
from typing import Dict, List, Optional

_DEGREE_PATTERNS = [
    ("Ph.D.", re.compile(r"\b(?:ph\.?d\.?|doctorate|doctor of philosophy)\b", re.IGNORECASE)),
    ("Master's", re.compile(r"\b(?:m\.?s\.?|m\.?sc\.?|m\.?tech\.?|mba|master(?:'s)?)\b", re.IGNORECASE)),
    ("Bachelor's", re.compile(r"\b(?:b\.?s\.?|b\.?sc\.?|b\.?tech\.?|b\.?e\.?|bachelor(?:'s)?)\b", re.IGNORECASE)),
    ("Associate", re.compile(r"\b(?:a\.?s\.?|a\.?a\.?|associate(?:'s)?)\b", re.IGNORECASE)),
]
_GPA_RE = re.compile(r"\bGPA\s*[:\-]?\s*(\d(?:\.\d{1,2})?)(?:\s*/\s*(\d(?:\.\d+)?))?", re.IGNORECASE)
_YEAR_RE = re.compile(r"\b((?:19|20)\d{2})\b")


def extract_education_details(text: str) -> Dict[str, Optional[str] | List[str] | List[int]]:
    """Extract normalized degrees, GPA string, and graduation years from resume text."""
    degrees: List[str] = []
    for label, pattern in _DEGREE_PATTERNS:
        if pattern.search(text):
            degrees.append(label)

    gpa_match = _GPA_RE.search(text)
    gpa: Optional[str] = None
    if gpa_match:
        val = gpa_match.group(1)
        scale = gpa_match.group(2)
        gpa = f"{val}/{scale}" if scale else val

    years = sorted({int(y) for y in _YEAR_RE.findall(text) if 1980 <= int(y) <= 2035})
    return {
        "degrees": degrees,
        "highest_degree": degrees[0] if degrees else None,
        "gpa": gpa,
        "years": years,
    }
