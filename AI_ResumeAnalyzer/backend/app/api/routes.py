from datetime import datetime, timedelta, timezone
import json
import logging
import re
from typing import Optional

import bcrypt
from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.database import Resume, SessionLocal, User
from app.nlp.parser import REAL_SKILLS, process_resume_file

logger = logging.getLogger(__name__)

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = (".pdf", ".docx", ".txt")
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_SKILL_PATTERNS = {
    skill: re.compile(rf"(?<![A-Za-z0-9_]){re.escape(skill.lower())}(?![A-Za-z0-9_])")
    for skill in REAL_SKILLS
}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
router = APIRouter()


def get_db():
    """Yield a SQLAlchemy session and ensure it is closed."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class UserCreate(BaseModel):
    """Request payload for registering a new user."""

    name: str = Field(..., min_length=1, max_length=120)
    email: str
    password: str = Field(..., min_length=8, max_length=128)

    @field_validator("name")
    @classmethod
    def strip_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Name must not be blank")
        return cleaned

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        cleaned = value.strip().lower()
        if not _EMAIL_RE.match(cleaned):
            raise ValueError("Invalid email address")
        return cleaned


class SettingsUpdate(BaseModel):
    """Validated payload for updating profile name or password."""

    name: Optional[str] = Field(default=None, min_length=1, max_length=120)
    password: Optional[str] = Field(default=None, min_length=8, max_length=128)

    @field_validator("name")
    @classmethod
    def strip_name(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Name must not be blank")
        return cleaned


class UserResponse(BaseModel):
    """Public user representation without password hash."""

    id: int
    name: str
    email: str
    role: str


class JobMatchRequest(BaseModel):
    """Request payload for matching a resume against a job description."""

    job_description: str = Field(..., min_length=1)
    resume_id: Optional[int] = None


def create_access_token(data: dict) -> str:
    """Sign a JWT access token using configured settings."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def _verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """Resolve and verify the currently authenticated user from a Bearer JWT."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email = payload.get("sub")
        if not email:
            raise credentials_exception
    except JWTError as exc:
        raise credentials_exception from exc

    user = db.query(User).filter(User.email == email.lower()).first()
    if user is None:
        raise credentials_exception
    return user


@router.post("/auth/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user account."""
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=_hash_password(user.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully"}


@router.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Authenticate user credentials and issue a Bearer access token."""
    normalized_email = form_data.username.strip().lower()
    user = db.query(User).filter(User.email == normalized_email).first()
    if not user or not _verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    access_token = create_access_token(data={"sub": user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {"id": user.id, "name": user.name, "email": user.email},
    }


@router.get("/auth/me")
def read_users_me(current_user: User = Depends(get_current_user)):
    """Return the authenticated user's profile."""
    return {"id": current_user.id, "name": current_user.name, "email": current_user.email}


@router.put("/auth/settings")
def update_settings(
    updates: SettingsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update authenticated user's display name and/or password."""
    if updates.name is not None:
        current_user.name = updates.name
    if updates.password is not None:
        current_user.hashed_password = _hash_password(updates.password)
    db.commit()
    return {"message": "Settings updated"}


@router.post("/analyze-resume")
async def analyze_resume_endpoint(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Parse an uploaded PDF, DOCX, or TXT resume and persist analysis results."""
    filename = file.filename or ""
    if not filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX, and TXT files are supported.",
        )

    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail="File exceeds maximum allowed size of 5 MB.",
        )

    try:
        result = process_resume_file(content, filename)
        new_resume = Resume(
            title=filename,
            owner_id=current_user.id,
            score=result.get("overall_score", 0),
            analysis_data=json.dumps(result),
        )
        db.add(new_resume)
        db.commit()
        return {"status": "success", "data": result}
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error processing resume '%s'", filename)
        raise HTTPException(status_code=500, detail="Failed to process resume file.") from exc


@router.get("/history")
def get_history(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Return paginated resume analysis history for the current user."""
    resumes = (
        db.query(Resume)
        .filter(Resume.owner_id == current_user.id)
        .order_by(Resume.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return [
        {
            "id": r.id,
            "title": r.title,
            "score": r.score,
            "created_at": r.created_at,
            "analysis_data": json.loads(r.analysis_data) if r.analysis_data else None,
        }
        for r in resumes
    ]


@router.delete("/history/{item_id}")
def delete_history(
    item_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Delete a specific resume analysis owned by the current user."""
    resume = (
        db.query(Resume)
        .filter(Resume.id == item_id, Resume.owner_id == current_user.id)
        .first()
    )
    if not resume:
        raise HTTPException(status_code=404, detail="Analysis not found")
    db.delete(resume)
    db.commit()
    return {"message": "Deleted successfully"}


def _extract_skills_from_text(text: str) -> list[str]:
    lowered = text.lower()
    return [skill for skill, pattern in _SKILL_PATTERNS.items() if pattern.search(lowered)]


@router.post("/match-job")
def match_job(
    request: JobMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Compare a user's resume skills against skills extracted from a job description."""
    job_desc = request.job_description.strip()
    if not job_desc:
        raise HTTPException(status_code=400, detail="Job description must not be empty.")

    if request.resume_id is not None:
        resume = (
            db.query(Resume)
            .filter(Resume.id == request.resume_id, Resume.owner_id == current_user.id)
            .first()
        )
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found")
    else:
        resume = (
            db.query(Resume)
            .filter(Resume.owner_id == current_user.id)
            .order_by(Resume.created_at.desc())
            .first()
        )
        if not resume:
            raise HTTPException(status_code=400, detail="No resume uploaded yet")

    data = json.loads(resume.analysis_data) if resume.analysis_data else {}
    resume_skills = data.get("skills_found", [])
    resume_skills_lower = {skill.lower() for skill in resume_skills}

    jd_skills = _extract_skills_from_text(job_desc)
    if jd_skills:
        matched = [s for s in jd_skills if s.lower() in resume_skills_lower]
        missing = [s for s in jd_skills if s.lower() not in resume_skills_lower]
        match_score = int((len(matched) / len(jd_skills)) * 100)
    else:
        desc_words = set(re.findall(r"[A-Za-z0-9_+#.-]+", job_desc.lower()))
        matched = [s for s in resume_skills if s.lower() in desc_words]
        missing = []
        match_score = min(100, len(matched) * 15 + 30) if matched else 25

    recommendations = []
    if missing:
        recommendations.append(
            f"Highlight experience with missing role skills: {', '.join(missing[:5])}."
        )
    if match_score < 70:
        recommendations.append("Tailor your summary and bullet points to mirror job keywords.")
    else:
        recommendations.append("Strong skill alignment; emphasize measurable project impact.")

    return {
        "match_score": match_score,
        "matched_keywords": matched,
        "missing_keywords": missing,
        "recommendations": recommendations,
    }
