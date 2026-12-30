import re
from typing import List


def extract_cover_letter_highlights(resume_text: str, target_skills: List[str], max_items: int = 4) -> List[str]:
    """Select the highest-relevance resume lines aligned with target job skills."""
    if not resume_text or not target_skills:
        return []
    skills_low = [s.strip().lower() for s in target_skills if s.strip()]
    scored = []
    for raw_line in resume_text.splitlines():
        line = raw_line.lstrip("•-* ").strip()
        if len(line.split()) < 5:
            continue
        low = line.lower()
        hits = sum(1 for sk in skills_low if re.search(rf"\b{re.escape(sk)}\b", low))
        if hits > 0:
            has_num = 1 if re.search(r"\d+%?", line) else 0
            scored.append((hits * 2 + has_num, line))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [line for _, line in scored[:max_items]]
