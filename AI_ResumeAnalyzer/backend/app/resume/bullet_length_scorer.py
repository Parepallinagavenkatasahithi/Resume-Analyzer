from typing import List, Dict


def score_bullet_lengths(bullets: List[str], min_words: int = 12, max_words: int = 28) -> Dict[str, object]:
    """Evaluate bullet readability against a recommended 12–28 word window."""
    if not bullets:
        return {"total": 0, "optimal": 0, "too_short": 0, "too_long": 0, "score": 0}
    optimal = short = long_b = 0
    for b in bullets:
        w = len(b.lstrip("•-* ").split())
        if w < min_words:
            short += 1
        elif w > max_words:
            long_b += 1
        else:
            optimal += 1
    total = len(bullets)
    return {
        "total": total,
        "optimal": optimal,
        "too_short": short,
        "too_long": long_b,
        "score": round((optimal / total) * 100),
    }
