import re
from typing import Dict, List, Optional

SECTION_ALIASES: Dict[str, tuple[str, ...]] = {
    "summary": ("summary", "professional summary", "objective", "profile"),
    "experience": ("experience", "work experience", "employment", "work history"),
    "education": ("education", "academic background", "qualifications"),
    "skills": ("skills", "technical skills", "core competencies", "technologies"),
    "projects": ("projects", "key projects", "portfolio"),
    "certifications": ("certifications", "licenses", "certificates"),
}

_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RE = re.compile(r"(?:\+?\d[\d\s\-()]{7,}\d)")
_URL_RE = re.compile(r"https?://[^\s,;]+|(?:github|linkedin)\.com/[^\s,;]+", re.IGNORECASE)


def _match_heading(line: str) -> Optional[str]:
    cleaned = line.strip().rstrip(":").lower()
    if not cleaned or len(cleaned) > 40:
        return None
    for canonical, aliases in SECTION_ALIASES.items():
        if cleaned in aliases:
            return canonical
    return None


def extract_contact_info(text: str) -> Dict[str, Optional[str] | List[str]]:
    """Extract email, phone number, and profile links from resume text."""
    email_match = _EMAIL_RE.search(text)
    phone_match = _PHONE_RE.search(text)
    links = sorted(set(_URL_RE.findall(text)))
    return {
        "email": email_match.group(0) if email_match else None,
        "phone": phone_match.group(0).strip() if phone_match else None,
        "links": links,
    }


def split_resume_sections(text: str) -> Dict[str, str]:
    """Split resume text into canonical sections keyed by section name."""
    sections: Dict[str, List[str]] = {}
    current_section = "header"
    sections[current_section] = []

    for line in text.splitlines():
        heading = _match_heading(line)
        if heading:
            current_section = heading
            sections.setdefault(current_section, [])
            continue
        sections[current_section].append(line)

    return {
        name: "\n".join(lines).strip()
        for name, lines in sections.items()
        if "\n".join(lines).strip()
    }
