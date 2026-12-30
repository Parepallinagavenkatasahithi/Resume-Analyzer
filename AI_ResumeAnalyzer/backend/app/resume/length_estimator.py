import math
from typing import Dict


def estimate_resume_length(text: str, seniority: str = "mid") -> Dict[str, object]:
    """Estimate page count, reading time, and word-budget status by seniority."""
    words = len((text or "").split())
    est_pages = round(max(0.0, words / 450.0), 2)
    reading_seconds = int(math.ceil(words / 3.5)) if words else 0
    targets = {"entry": (300, 600), "mid": (400, 850), "senior": (550, 1100)}
    low, high = targets.get(seniority.lower(), (400, 850))
    status = "too_short" if words < low else ("too_long" if words > high else "optimal")
    return {
        "word_count": words,
        "estimated_pages": est_pages,
        "reading_time_seconds": reading_seconds,
        "recommended_range": [low, high],
        "status": status,
    }
