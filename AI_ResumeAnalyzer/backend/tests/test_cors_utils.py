import pytest

from app.core.cors_utils import parse_allowed_origins


def test_parse_allowed_origins_normalizes_and_deduplicates():
    origins = parse_allowed_origins("https://app.example.com/, http://localhost:3000, https://app.example.com")
    assert origins == ["https://app.example.com", "http://localhost:3000"]


def test_parse_allowed_origins_rejects_wildcard_with_credentials_and_bad_urls():
    with pytest.raises(ValueError):
        parse_allowed_origins("*", allow_credentials=True)

    with pytest.raises(ValueError):
        parse_allowed_origins("ftp://bad.example.com")

    assert parse_allowed_origins("*", allow_credentials=False) == ["*"]
