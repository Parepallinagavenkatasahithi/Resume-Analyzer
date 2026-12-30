import re
from typing import Dict

FIRST_PERSON_RE = re.compile(r"\b(I|me|my|mine|myself|we|our|ours)\b")


def check_first_person_pronouns(text: str) -> Dict[str, object]:
    """Count first-person pronouns that weaken formal resume bullet tone."""
    matches = FIRST_PERSON_RE.findall(text or "")
    counts: Dict[str, int] = {}
    for m in matches:
        key = m.lower()
        counts[key] = counts.get(key, 0) + 1
    return {"total_count": len(matches), "counts": counts, "has_pronouns": bool(matches)}
