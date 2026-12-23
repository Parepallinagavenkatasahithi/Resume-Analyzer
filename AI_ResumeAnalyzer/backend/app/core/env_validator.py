from typing import List

_INSECURE_SECRETS = frozenset({
    "",
    "supersecretkey_change_in_production",
    "supersecret_ai_resume_analyzer_key",
    "dev-only-insecure-secret-change-in-production",
    "dev-local-change-me",
    "changeme",
    "secret",
})


def validate_runtime_environment(
    app_env: str,
    secret_key: str,
    database_url: str,
) -> List[str]:
    """Return startup configuration errors for production safety checks."""
    errors: List[str] = []
    env_normalized = app_env.strip().lower()

    if not database_url.strip():
        errors.append("DATABASE_URL must not be empty.")

    if env_normalized in {"production", "prod"}:
        cleaned_secret = secret_key.strip()
        if cleaned_secret.lower() in _INSECURE_SECRETS:
            errors.append("SECRET_KEY uses a known insecure default value in production.")
        elif len(cleaned_secret) < 32:
            errors.append("SECRET_KEY must be at least 32 characters in production.")

        if database_url.strip().startswith("sqlite"):
            errors.append("Production deployments should not use local SQLite storage.")

    return errors


def assert_runtime_environment(app_env: str, secret_key: str, database_url: str) -> None:
    """Raise RuntimeError if startup configuration checks fail."""
    errors = validate_runtime_environment(app_env, secret_key, database_url)
    if errors:
        raise RuntimeError("; ".join(errors))
