import hashlib
from typing import Dict, Iterable, List


def compute_resume_fingerprint(text: str) -> str:
    """Compute a whitespace-normalized SHA-256 fingerprint for resume text."""
    normalized = " ".join(text.strip().lower().split())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def find_duplicate_resume_ids(
    records: Iterable[Dict[str, object]],
) -> List[List[int]]:
    """Group resume IDs sharing identical normalized content fingerprints."""
    buckets: Dict[str, List[int]] = {}
    for rec in records:
        text = str(rec.get("content") or rec.get("text") or "")
        if not text.strip():
            continue
        fp = compute_resume_fingerprint(text)
        buckets.setdefault(fp, []).append(int(rec["id"]))

    return [ids for ids in buckets.values() if len(ids) > 1]
