import re
from typing import Dict, List

WEAK_VERB_MAP: Dict[str, List[str]] = {
    "responsible for": ["Led", "Owned", "Directed"],
    "helped with": ["Collaborated on", "Accelerated", "Contributed to"],
    "worked on": ["Engineered", "Developed", "Delivered"],
    "assisted in": ["Supported", "Streamlined", "Coordinated"],
    "handled": ["Managed", "Resolved", "Executed"],
    "was tasked with": ["Spearheaded", "Architected", "Implemented"],
}


def suggest_stronger_verbs(bullets: List[str]) -> List[Dict[str, object]]:
    """Identify weak passive openers in bullets and suggest stronger action verbs."""
    findings: List[Dict[str, object]] = []
    for raw in bullets:
        cleaned = raw.lstrip("•-* ").strip()
        for weak, alternatives in WEAK_VERB_MAP.items():
            if re.match(rf"^{re.escape(weak)}\b", cleaned, flags=re.IGNORECASE):
                findings.append({"bullet": cleaned, "weak_phrase": weak, "alternatives": alternatives})
                break
    return findings
