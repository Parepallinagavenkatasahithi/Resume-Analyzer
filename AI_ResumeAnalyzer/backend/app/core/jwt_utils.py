from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Literal
import uuid

from jose import JWTError, jwt

TokenType = Literal["access", "refresh"]


def issue_typed_token(
    subject: str,
    secret_key: str,
    token_type: TokenType = "access",
    expires_minutes: int = 30,
    algorithm: str = "HS256",
    extra_claims: Dict[str, Any] | None = None,
) -> str:
    """Issue a signed JWT with explicit token type and unique jti claim."""
    now = datetime.now(timezone.utc)
    payload: Dict[str, Any] = {
        "sub": subject,
        "type": token_type,
        "jti": uuid.uuid4().hex,
        "iat": now,
        "exp": now + timedelta(minutes=expires_minutes),
    }
    if extra_claims:
        payload.update(extra_claims)
    return jwt.encode(payload, secret_key, algorithm=algorithm)


def decode_typed_token(
    token: str,
    secret_key: str,
    expected_type: TokenType = "access",
    algorithm: str = "HS256",
) -> Dict[str, Any]:
    """Decode and validate a JWT while enforcing expected token type isolation."""
    payload = jwt.decode(token, secret_key, algorithms=[algorithm])
    token_type = payload.get("type")
    if token_type != expected_type:
        raise JWTError(f"Expected '{expected_type}' token, got '{token_type}'")
    if not payload.get("sub") or not payload.get("jti"):
        raise JWTError("Token missing required subject or jti claim")
    return payload
