from collections import Counter
import math
import re
from typing import Dict, Iterable, List

_STOPWORDS = frozenset({
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "it", "of", "on", "or", "that", "the", "to", "with",
    "we", "you", "your", "our", "will", "this", "have", "has",
})

_TOKEN_RE = re.compile(r"[A-Za-z0-9_+#.-]+")


def tokenize_keywords(text: str) -> List[str]:
    """Tokenize text into normalized non-stopword terms."""
    tokens = []
    for raw in _TOKEN_RE.findall(text.lower()):
        cleaned = raw.strip(".,-")
        if len(cleaned) >= 2 and cleaned not in _STOPWORDS:
            tokens.append(cleaned)
    return tokens


def compute_tf_cosine_similarity(text_a: str, text_b: str) -> float:
    """Compute term-frequency cosine similarity in [0.0, 1.0]."""
    counts_a = Counter(tokenize_keywords(text_a))
    counts_b = Counter(tokenize_keywords(text_b))
    if not counts_a or not counts_b:
        return 0.0

    shared = set(counts_a).intersection(counts_b)
    dot = sum(counts_a[tok] * counts_b[tok] for tok in shared)
    norm_a = math.sqrt(sum(v * v for v in counts_a.values()))
    norm_b = math.sqrt(sum(v * v for v in counts_b.values()))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return round(dot / (norm_a * norm_b), 4)


def analyze_keyword_gap(
    resume_text: str,
    job_description: str,
    priority_terms: Iterable[str] | None = None,
    top_n: int = 10,
) -> Dict[str, object]:
    """Identify matched and missing high-frequency job terms against a resume."""
    resume_tokens = set(tokenize_keywords(resume_text))
    jd_counts = Counter(tokenize_keywords(job_description))

    if priority_terms is not None:
        target_terms = [t.strip().lower() for t in priority_terms if t.strip()]
    else:
        target_terms = [term for term, _ in jd_counts.most_common(max(1, top_n))]

    matched = [term for term in target_terms if term in resume_tokens]
    missing = [term for term in target_terms if term not in resume_tokens]
    coverage = round((len(matched) / len(target_terms)) * 100, 1) if target_terms else 0.0

    return {
        "coverage_percent": coverage,
        "cosine_similarity": compute_tf_cosine_similarity(resume_text, job_description),
        "matched_terms": matched,
        "missing_terms": missing,
    }
