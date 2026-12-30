from typing import Dict, List

PAST_VERBS = {"built", "developed", "led", "created", "designed", "implemented", "launched", "reduced", "improved", "managed", "migrated"}
PRESENT_VERBS = {"build", "builds", "develop", "develops", "lead", "leads", "create", "design", "implement", "launch", "reduce", "improve", "manage", "migrate"}


def check_tense_consistency(bullets: List[str]) -> Dict[str, object]:
    """Compare leading verb tenses across resume bullet points."""
    past = 0
    present = 0
    for b in bullets:
        cleaned = b.lstrip("•-* ").strip()
        if not cleaned:
            continue
        first = cleaned.split()[0].lower().rstrip(".,;:")
        if first in PAST_VERBS:
            past += 1
        elif first in PRESENT_VERBS:
            present += 1
    consistent = not (past > 0 and present > 0)
    return {"past_count": past, "present_count": present, "consistent": consistent}
