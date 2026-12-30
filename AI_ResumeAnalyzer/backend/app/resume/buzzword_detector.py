import re
from typing import Dict, List

BUZZWORD_SUGGESTIONS: Dict[str, str] = {
    "synergy": "Describe the cross-team outcome or metric achieved.",
    "rockstar": "Replace with specific role and quantified impact.",
    "ninja": "Use concrete technical expertise and shipped systems.",
    "guru": "Show measurable leadership, mentoring, or architecture results.",
    "team player": "Give an example of collaborating across functions to deliver.",
    "hard worker": "Replace with output, scope, or reliability metrics.",
    "go-getter": "Demonstrate initiative with a concrete launched project.",
    "think outside the box": "Describe the novel solution and its business impact.",
    "detail-oriented": "Cite accuracy, defect reduction, or QA metrics.",
}


def detect_buzzwords(text: str) -> List[Dict[str, str]]:
    """Detect overused resume clichés and return actionable replacements."""
    if not text:
        return []
    hits: List[Dict[str, str]] = []
    for phrase, suggestion in BUZZWORD_SUGGESTIONS.items():
        if re.search(rf"\b{re.escape(phrase)}\b", text, flags=re.IGNORECASE):
            hits.append({"phrase": phrase, "suggestion": suggestion})
    return hits
