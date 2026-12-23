from typing import List

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

from app.nlp.parser import REAL_JOBS, REAL_SKILLS

jobs_router = APIRouter(prefix="/jobs", tags=["jobs"])


class SkillMatchQuery(BaseModel):
    """Request payload for matching candidate skills against the job catalog."""

    skills: List[str] = Field(default_factory=list)
    limit: int = Field(default=5, ge=1, le=50)


@jobs_router.get("/catalog")
def list_job_catalog(
    skill: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
):
    """Return available benchmark jobs, optionally filtered by a required skill."""
    results = REAL_JOBS
    if skill and skill.strip():
        target = skill.strip().lower()
        results = [
            job
            for job in REAL_JOBS
            if any(req.lower() == target for req in job["required"])
        ]
    return {"total": len(results), "items": results[:limit], "known_skills": REAL_SKILLS}


@jobs_router.post("/recommend")
def recommend_jobs_for_skills(payload: SkillMatchQuery):
    """Rank benchmark jobs by overlap with a provided skill list."""
    skill_set = {s.strip().lower() for s in payload.skills if s.strip()}
    ranked = []
    for job in REAL_JOBS:
        required = job["required"]
        matched = [req for req in required if req.lower() in skill_set]
        missing = [req for req in required if req.lower() not in skill_set]
        score = int((len(matched) / len(required)) * 100) if required else 0
        ranked.append({
            "title": job["title"],
            "company": job["company"],
            "match_score": score,
            "matched_skills": matched,
            "missing_skills": missing,
        })
    ranked.sort(key=lambda item: (-item["match_score"], item["title"]))
    return {"recommendations": ranked[: payload.limit]}
