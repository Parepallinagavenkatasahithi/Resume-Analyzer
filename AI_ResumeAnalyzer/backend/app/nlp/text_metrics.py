import re
from typing import Dict, List

ACTION_VERBS = frozenset({
    "architected",
    "automated",
    "built",
    "created",
    "delivered",
    "designed",
    "developed",
    "engineered",
    "improved",
    "implemented",
    "launched",
    "led",
    "mentored",
    "migrated",
    "optimized",
    "reduced",
    "scaled",
    "streamlined",
})

_WORD_RE = re.compile(r"[A-Za-z0-9_+#.-]+")
_SENTENCE_SPLIT_RE = re.compile(r"[.!?]+")


def extract_action_verbs(text: str) -> List[str]:
    """Return sorted unique resume action verbs found in text."""
    tokens = {tok.lower().strip(".,;:()") for tok in _WORD_RE.findall(text)}
    return sorted(tokens.intersection(ACTION_VERBS))


def compute_bullet_density(text: str) -> float:
    """Return the fraction of non-empty lines formatted as bullet items."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return 0.0
    bullet_lines = sum(1 for line in lines if line.startswith(("-", "*", "•")))
    return round(bullet_lines / len(lines), 3)


def compute_readability_metrics(text: str) -> Dict[str, float | int | List[str]]:
    """Compute structural readability and impact-language metrics for resume text."""
    words = _WORD_RE.findall(text)
    word_count = len(words)
    if word_count == 0:
        return {
            "word_count": 0,
            "sentence_count": 0,
            "avg_words_per_sentence": 0.0,
            "lexical_diversity": 0.0,
            "bullet_density": 0.0,
            "action_verbs": [],
            "estimated_read_seconds": 0,
        }

    sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text) if s.strip()]
    sentence_count = max(1, len(sentences))
    unique_words = {w.lower() for w in words}
    action_verbs = extract_action_verbs(text)

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "avg_words_per_sentence": round(word_count / sentence_count, 2),
        "lexical_diversity": round(len(unique_words) / word_count, 3),
        "bullet_density": compute_bullet_density(text),
        "action_verbs": action_verbs,
        "estimated_read_seconds": max(1, round((word_count / 220) * 60)),
    }
