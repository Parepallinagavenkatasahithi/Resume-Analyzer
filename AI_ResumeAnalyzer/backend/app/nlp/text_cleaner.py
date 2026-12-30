import re

COMMON_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "it", "of", "on", "or", "that", "the", "to", "with",
}


def clean_resume_text(text: str, remove_stopwords: bool = False) -> str:
    """Normalize whitespace, smart quotes, and optional English stopwords before NLP scoring."""
    if not text:
        return ""
    norm = text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    norm = re.sub(r"[ \t]+", " ", norm)
    norm = re.sub(r"\n{3,}", "\n\n", norm).strip()
    if not remove_stopwords:
        return norm
    tokens = [tok for tok in norm.split() if tok.lower().strip(".,;:!?") not in COMMON_STOPWORDS]
    return " ".join(tokens)
