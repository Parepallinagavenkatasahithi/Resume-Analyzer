from collections import Counter
import re
from typing import Dict, List

_TOKEN_RE = re.compile(r"[A-Za-z0-9_+#.-]+")
_IGNORE_WORDS = frozenset({
    "and", "the", "for", "with", "from", "that", "this", "are", "was", "were",
    "into", "across", "using", "built", "developed", "experience", "skills",
})


def analyze_keyword_density(
    text: str,
    max_density_percent: float = 5.0,
) -> Dict[str, object]:
    """Measure term density and flag over-repeated keyword stuffing."""
    tokens = [
        tok.lower().strip(".,-")
        for tok in _TOKEN_RE.findall(text)
        if len(tok.strip(".,-")) >= 3 and tok.lower().strip(".,-") not in _IGNORE_WORDS
    ]
    total_tokens = len(tokens)
    if total_tokens == 0:
        return {
            "total_tokens": 0,
            "stuffed_keywords": [],
            "top_keywords": [],
            "is_balanced": True,
        }

    counts = Counter(tokens)
    top_keywords: List[Dict[str, object]] = []
    stuffed: List[Dict[str, object]] = []

    for term, count in counts.most_common(15):
        density = round((count / total_tokens) * 100.0, 2)
        entry = {"term": term, "count": count, "density_percent": density}
        top_keywords.append(entry)
        if count >= 3 and density > max_density_percent:
            stuffed.append(entry)

    return {
        "total_tokens": total_tokens,
        "stuffed_keywords": stuffed,
        "top_keywords": top_keywords[:5],
        "is_balanced": len(stuffed) == 0,
    }
