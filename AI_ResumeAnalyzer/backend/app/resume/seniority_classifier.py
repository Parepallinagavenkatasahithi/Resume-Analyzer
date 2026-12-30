import re
from typing import Dict


def classify_seniority(text: str, years_experience: float = 0.0) -> Dict[str, str]:
    """Classify likely seniority tier from title signals and experience years."""
    low = (text or "").lower()
    if re.search(r"\b(principal|distinguished|vp|director|head of)\b", low) or years_experience >= 10:
        return {"level": "Principal/Leadership", "source": "title_or_years"}
    if re.search(r"\b(staff|lead|architect|tech lead)\b", low) or years_experience >= 7:
        return {"level": "Staff/Lead", "source": "title_or_years"}
    if re.search(r"\b(senior|sr\.)\b", low) or years_experience >= 4:
        return {"level": "Senior", "source": "title_or_years"}
    if re.search(r"\b(intern|junior|jr\.|entry[- ]level|graduate)\b", low) or years_experience < 2:
        return {"level": "Junior/Entry", "source": "title_or_years"}
    return {"level": "Mid-Level", "source": "years_default"}
