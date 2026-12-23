from jose import JWTError
import pytest

from app.core.jwt_utils import decode_typed_token, issue_typed_token

SECRET = "unit-test-secret-key-32-bytes-minimum"


def test_issue_and_decode_typed_tokens():
    access = issue_typed_token("ada@example.com", SECRET, token_type="access", expires_minutes=15)
    refresh = issue_typed_token("ada@example.com", SECRET, token_type="refresh", expires_minutes=60)

    access_claims = decode_typed_token(access, SECRET, expected_type="access")
    refresh_claims = decode_typed_token(refresh, SECRET, expected_type="refresh")

    assert access_claims["sub"] == "ada@example.com"
    assert access_claims["jti"] != refresh_claims["jti"]


def test_decode_rejects_mismatched_token_type():
    refresh = issue_typed_token("ada@example.com", SECRET, token_type="refresh")
    with pytest.raises(JWTError):
        decode_typed_token(refresh, SECRET, expected_type="access")
