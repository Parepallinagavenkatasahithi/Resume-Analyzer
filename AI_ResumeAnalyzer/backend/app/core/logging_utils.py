import logging
import re
from typing import Any, Dict

SENSITIVE_KEYS = frozenset({
    "password",
    "hashed_password",
    "secret",
    "secret_key",
    "token",
    "access_token",
    "refresh_token",
    "authorization",
    "api_key",
})

_BEARER_RE = re.compile(r"(Bearer\s+)[A-Za-z0-9\-._~+/]+=*", re.IGNORECASE)
_JWT_RE = re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b")
_KV_SECRET_RE = re.compile(
    r"((?:password|secret_key|secret|token|api_key)\s*[=:]\s*)([^\s,;]+)",
    re.IGNORECASE,
)


def redact_sensitive_text(text: str) -> str:
    """Mask bearer tokens, JWTs, and key=value secrets in log strings."""
    masked = _BEARER_RE.sub(r"\1[REDACTED]", text)
    masked = _JWT_RE.sub("[REDACTED_JWT]", masked)
    masked = _KV_SECRET_RE.sub(r"\1[REDACTED]", masked)
    return masked


def redact_sensitive_dict(data: Any) -> Any:
    """Recursively redact sensitive keys inside dict/list structures."""
    if isinstance(data, dict):
        sanitized: Dict[Any, Any] = {}
        for key, value in data.items():
            if str(key).strip().lower() in SENSITIVE_KEYS:
                sanitized[key] = "[REDACTED]"
            else:
                sanitized[key] = redact_sensitive_dict(value)
        return sanitized
    if isinstance(data, list):
        return [redact_sensitive_dict(item) for item in data]
    if isinstance(data, str):
        return redact_sensitive_text(data)
    return data


class SecretRedactionFilter(logging.Filter):
    """Logging filter that redacts sensitive credentials from log records."""

    def filter(self, record: logging.LogRecord) -> bool:
        rendered = record.getMessage()
        record.msg = redact_sensitive_text(rendered)
        record.args = ()
        return True
