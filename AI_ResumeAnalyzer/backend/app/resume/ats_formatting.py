from typing import Dict, List


def check_ats_formatting(text: str) -> Dict[str, object]:
    """Flag text artifacts that commonly break ATS parsers."""
    warnings: List[str] = []
    if not text or not text.strip():
        return {"ats_friendly": False, "warnings": ["Document text is empty."]}
    if text.count("\t") >= 5:
        warnings.append("Excessive tab characters detected (possible multi-column layout).")
    if text.count("|") >= 10:
        warnings.append("Frequent pipe separators detected (possible ASCII table layout).")
    lines = text.splitlines()
    if len(lines) == 1 and len(text.split()) > 80:
        warnings.append("Text lacks line breaks; headings and bullets may have collapsed.")
    if any(ch in text for ch in ("■", "◆", "★", "►")):
        warnings.append("Decorative Unicode symbols detected; prefer standard bullet characters.")
    return {"ats_friendly": len(warnings) == 0, "warnings": warnings}
