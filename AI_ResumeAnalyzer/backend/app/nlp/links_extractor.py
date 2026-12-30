import re
from typing import Dict, List

URL_RE = re.compile(r"https?://[^\s<>)\],;\"']+")


def extract_profile_links(text: str) -> Dict[str, List[str]]:
    """Categorize portfolio, GitHub, LinkedIn, and other HTTP(S) links from resume text."""
    links: Dict[str, List[str]] = {"github": [], "linkedin": [], "portfolio": []}
    if not text:
        return links
    seen = set()
    for raw in URL_RE.findall(text):
        url = raw.rstrip(".")
        if url in seen:
            continue
        seen.add(url)
        low = url.lower()
        if "github.com/" in low:
            links["github"].append(url)
        elif "linkedin.com/" in low:
            links["linkedin"].append(url)
        else:
            links["portfolio"].append(url)
    return links
