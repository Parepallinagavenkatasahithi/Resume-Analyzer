import re
from typing import Dict, List

_METRIC_RE = re.compile(
    r"\b\d+(?:\.\d+)?%|\$\d[\d,]*(?:[kKmMbB])?|\b\d+(?:,\d{3})+\b|\b\d+\+?\s+(?:users?|clients?|customers?|requests?|ms|x|times|engineers?|projects?)\b",
    re.IGNORECASE,
)
_LEADING_BULLET_RE = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+(.+)$")


def extract_bullet_lines(text: str) -> List[str]:
    """Extract cleaned bullet-point lines from resume text."""
    bullets: List[str] = []
    for line in text.splitlines():
        match = _LEADING_BULLET_RE.match(line)
        if match:
            bullets.append(match.group(1).strip())
    return bullets


def score_achievements(text: str) -> Dict[str, object]:
    """Evaluate how many resume bullet points include quantified impact metrics."""
    bullets = extract_bullet_lines(text)
    if not bullets:
        return {
            "total_bullets": 0,
            "quantified_bullets": [],
            "unquantified_bullets": [],
            "impact_ratio": 0.0,
        }

    quantified: List[str] = []
    unquantified: List[str] = []
    for bullet in bullets:
        if _METRIC_RE.search(bullet):
            quantified.append(bullet)
        else:
            unquantified.append(bullet)

    return {
        "total_bullets": len(bullets),
        "quantified_bullets": quantified,
        "unquantified_bullets": unquantified,
        "impact_ratio": round(len(quantified) / len(bullets), 3),
    }
