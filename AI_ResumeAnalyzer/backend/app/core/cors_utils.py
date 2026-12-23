from typing import List
from urllib.parse import urlparse


def parse_allowed_origins(raw_origins: str, allow_credentials: bool = True) -> List[str]:
    """Parse and validate comma-separated CORS origins, blocking wildcards with credentials."""
    cleaned: List[str] = []
    for entry in raw_origins.split(","):
        origin = entry.strip().rstrip("/")
        if not origin:
            continue
        if origin == "*":
            if allow_credentials:
                raise ValueError("Wildcard '*' CORS origin cannot be used with allow_credentials=True.")
            cleaned.append(origin)
            continue

        parsed = urlparse(origin)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"Invalid CORS origin: '{origin}'")
        normalized = f"{parsed.scheme}://{parsed.netloc}"
        if normalized not in cleaned:
            cleaned.append(normalized)

    return cleaned
