from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class UserProfileOut(BaseModel):
    """Public user profile returned by auth endpoints."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: str = "user"


class TokenResponse(BaseModel):
    """Bearer JWT authentication response."""

    access_token: str
    token_type: str = "bearer"
    user: UserProfileOut


class JobRecommendationOut(BaseModel):
    """Recommended job role summary computed from resume skills."""

    title: str
    company: str
    match_score: int = Field(..., ge=0, le=100)
    matched_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)


class ResumeAnalysisOut(BaseModel):
    """Structured resume analysis payload."""

    filename: str
    overall_score: int = Field(..., ge=0, le=100)
    skills_found: List[str] = Field(default_factory=list)
    extracted_text_preview: str = ""
    top_jobs: List[JobRecommendationOut] = Field(default_factory=list)


class ResumeHistoryItemOut(BaseModel):
    """Persisted resume history item returned to clients."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    score: float = Field(..., ge=0.0, le=100.0)
    created_at: datetime
    analysis_data: Optional[ResumeAnalysisOut] = None


class JobMatchResponseOut(BaseModel):
    """Response payload for /api/match-job."""

    match_score: int = Field(..., ge=0, le=100)
    matched_keywords: List[str] = Field(default_factory=list)
    missing_keywords: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
