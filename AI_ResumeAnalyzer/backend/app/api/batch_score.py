from typing import List, Dict


def summarize_batch_scores(candidates: List[Dict[str, object]], pass_threshold: float = 70.0) -> Dict[str, object]:
    """Rank candidate resume scores and report pass count and average."""
    if not candidates:
        return {"count": 0, "passed": 0, "average_score": 0.0, "ranked": []}
    ranked = sorted(candidates, key=lambda c: float(c.get("score", 0.0)), reverse=True)
    scores = [float(c.get("score", 0.0)) for c in ranked]
    passed = sum(1 for s in scores if s >= pass_threshold)
    return {
        "count": len(ranked),
        "passed": passed,
        "average_score": round(sum(scores) / len(scores), 2),
        "ranked": ranked,
    }
