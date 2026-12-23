import os
from pathlib import Path
from typing import Tuple

PDF_MAGIC = b"%PDF-"
DOCX_ZIP_MAGIC = b"PK\x03\x04"
ALLOWED_EXTENSIONS = (".pdf", ".docx", ".txt")
DEFAULT_MAX_BYTES = 5 * 1024 * 1024


def sanitize_filename(filename: str) -> str:
    """Strip directory traversal components and normalize an uploaded filename."""
    base = os.path.basename(filename.strip())
    return base or "resume.txt"


def validate_resume_upload(
    filename: str,
    content: bytes,
    max_bytes: int = DEFAULT_MAX_BYTES,
) -> Tuple[bool, str]:
    """Validate file extension, size bounds, and magic-byte content signature."""
    cleaned_name = sanitize_filename(filename)
    ext = Path(cleaned_name).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        return False, "Only PDF, DOCX, and TXT files are supported."

    if not content:
        return False, "Uploaded file is empty."

    if len(content) > max_bytes:
        return False, f"File exceeds maximum allowed size of {max_bytes // (1024 * 1024)} MB."

    if ext == ".pdf" and not content.lstrip().startswith(PDF_MAGIC):
        return False, "Invalid PDF file signature."

    if ext == ".docx" and not content.startswith(DOCX_ZIP_MAGIC):
        return False, "Invalid DOCX file signature."

    if ext == ".txt":
        if b"\x00" in content:
            return False, "Invalid TXT payload: binary null bytes detected."
        try:
            content.decode("utf-8")
        except UnicodeDecodeError:
            return False, "TXT resume must be valid UTF-8 text."

    return True, cleaned_name
