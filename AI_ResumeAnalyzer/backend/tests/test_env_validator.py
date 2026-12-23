import pytest

from app.core.env_validator import assert_runtime_environment, validate_runtime_environment


def test_validate_runtime_environment_allows_dev_defaults():
    assert validate_runtime_environment("development", "dev-local-change-me", "sqlite:///./sql_app.db") == []


def test_validate_runtime_environment_enforces_production_secrets_and_db():
    errors = validate_runtime_environment(
        "production",
        "supersecretkey_change_in_production",
        "sqlite:///./sql_app.db",
    )
    assert len(errors) == 2

    with pytest.raises(RuntimeError):
        assert_runtime_environment("production", "short-key", "postgresql://db/app")

    assert (
        validate_runtime_environment(
            "production",
            "x" * 40,
            "postgresql://user:pass@db.internal:5432/resumes",
        )
        == []
    )
