from datetime import datetime, timezone
import pytest
from pydantic import ValidationError

from app.models.schemas import (
    JobMatchResponseOut,
    ResumeAnalysisOut,
    ResumeHistoryItemOut,
    TokenResponse,
)


def test_token_and_history_schemas_validate():
    token = TokenResponse(
        access_token="jwt-token",
        user={"id": 1, "name": "Ada", "email": "ada@example.com"},
    )
    assert token.token_type == "bearer"
    assert token.user.role == "user"

    history_item = ResumeHistoryItemOut(
        id=10,
        title="ada_cv.pdf",
        score=88.5,
        created_at=datetime.now(timezone.utc),
        analysis_data=ResumeAnalysisOut(
            filename="ada_cv.pdf",
            overall_score=88,
            skills_found=["Python", "FastAPI"],
        ),
    )
    assert history_item.analysis_data is not None
    assert history_item.analysis_data.skills_found == ["Python", "FastAPI"]


def test_schemas_enforce_score_bounds():
    with pytest.raises(ValidationError):
        JobMatchResponseOut(match_score=150)
    with pytest.raises(ValidationError):
        ResumeAnalysisOut(filename="cv.pdf", overall_score=-5)
