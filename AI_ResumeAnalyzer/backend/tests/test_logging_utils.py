import logging

from app.core.logging_utils import (
    SecretRedactionFilter,
    redact_sensitive_dict,
    redact_sensitive_text,
)


def test_redact_sensitive_text_masks_tokens_and_passwords():
    raw = "Authorization: Bearer abc.def.ghi password=mysecret123"
    masked = redact_sensitive_text(raw)
    assert "abc.def.ghi" not in masked
    assert "mysecret123" not in masked
    assert "Bearer [REDACTED]" in masked

    jwt_msg = "Token eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJhIn0.sigval failed"
    assert "[REDACTED_JWT]" in redact_sensitive_text(jwt_msg)


def test_redact_sensitive_dict_and_logging_filter():
    payload = {
        "user": {"email": "a@b.com", "password": "secret"},
        "access_token": "tok-123",
        "items": [{"token": "xyz", "title": "resume.pdf"}],
    }
    redacted = redact_sensitive_dict(payload)
    assert redacted["user"]["password"] == "[REDACTED]"
    assert redacted["access_token"] == "[REDACTED]"
    assert redacted["items"][0]["token"] == "[REDACTED]"
    assert redacted["items"][0]["title"] == "resume.pdf"

    record = logging.LogRecord("app", logging.INFO, __file__, 1, "Auth Bearer supersecrettoken", (), None)
    assert SecretRedactionFilter().filter(record) is True
    assert "supersecrettoken" not in record.getMessage()
