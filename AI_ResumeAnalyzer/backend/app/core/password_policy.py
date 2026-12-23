import re
from typing import Dict, List

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128

_COMMON_PASSWORDS = frozenset({
    "password",
    "password123",
    "12345678",
    "qwerty123",
    "letmein1",
    "admin123",
    "welcome1",
})


def evaluate_password_strength(
    password: str,
    email: str | None = None,
) -> Dict[str, object]:
    """Validate password complexity and return strength score and unmet rules."""
    issues: List[str] = []

    if len(password) < MIN_PASSWORD_LENGTH:
        issues.append(f"Password must be at least {MIN_PASSWORD_LENGTH} characters.")
    if len(password) > MAX_PASSWORD_LENGTH:
        issues.append(f"Password must not exceed {MAX_PASSWORD_LENGTH} characters.")
    if password.strip().lower() in _COMMON_PASSWORDS:
        issues.append("Password is too common.")
    if not re.search(r"[A-Za-z]", password):
        issues.append("Password must include at least one letter.")
    if not re.search(r"\d", password):
        issues.append("Password must include at least one digit.")

    if email:
        local_part = email.split("@", 1)[0].strip().lower()
        if len(local_part) >= 3 and local_part in password.lower():
            issues.append("Password must not contain your email username.")

    score = 0
    if len(password) >= MIN_PASSWORD_LENGTH:
        score += 1
    if len(password) >= 12:
        score += 1
    if re.search(r"[a-z]", password) and re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    return {
        "valid": len(issues) == 0,
        "strength_score": score,
        "issues": issues,
    }
