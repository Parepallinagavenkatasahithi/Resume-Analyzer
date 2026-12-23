from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.database import SessionLocal

health_router = APIRouter(prefix="/health", tags=["health"])


def get_health_db():
    """Yield a database session for readiness verification."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@health_router.get("/live")
def liveness_probe():
    """Return process liveness status without external dependencies."""
    return {"status": "alive"}


@health_router.get("/ready")
def readiness_probe(db: Session = Depends(get_health_db)):
    """Verify database connectivity for orchestrator readiness checks."""
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ready", "database": "ok"}
    except Exception:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "database": "error"},
        )
