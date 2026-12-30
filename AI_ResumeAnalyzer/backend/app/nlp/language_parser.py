import re
from typing import List, Dict

KNOWN_LANGUAGES = (
    "English", "Spanish", "French", "German", "Mandarin", "Chinese",
    "Hindi", "Telugu", "Tamil", "Japanese", "Korean", "Arabic",
    "Portuguese", "Italian", "Russian", "Dutch",
)
LEVEL_RE = re.compile(r"\b(native|bilingual|fluent|professional|proficient|intermediate|conversational|basic|beginner|C2|C1|B2|B1|A2|A1)\b", re.IGNORECASE)


def extract_languages(text: str) -> List[Dict[str, str]]:
    """Extract spoken/written languages with optional proficiency level."""
    if not text:
        return []
    results: List[Dict[str, str]] = []
    for line in text.splitlines():
        for lang in KNOWN_LANGUAGES:
            if re.search(rf"\b{re.escape(lang)}\b", line, flags=re.IGNORECASE):
                m = LEVEL_RE.search(line)
                results.append({
                    "language": lang,
                    "proficiency": m.group(1).title() if m else "Unspecified",
                })
    seen = set()
    unique: List[Dict[str, str]] = []
    for item in results:
        if item["language"] not in seen:
            seen.add(item["language"])
            unique.append(item)
    return unique
