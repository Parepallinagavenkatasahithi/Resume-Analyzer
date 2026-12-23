from sqlalchemy import inspect
from sqlalchemy.orm import sessionmaker

from app.models.database import Base, Resume, User, create_db_engine


def test_create_db_engine_sqlite_and_indexes():
    engine = create_db_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    assert {"users", "resumes"}.issubset(tables)

    resume_indexes = {idx["column_names"][0] for idx in inspector.get_indexes("resumes") if idx["column_names"]}
    assert "owner_id" in resume_indexes
    assert "created_at" in resume_indexes


def test_user_resume_cascade_delete():
    engine = create_db_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)

    with Session() as db:
        user = User(name="Ada", email="ada@example.com", hashed_password="hash")
        db.add(user)
        db.commit()
        db.refresh(user)

        resume = Resume(title="ada_cv.pdf", owner_id=user.id, score=88.0)
        db.add(resume)
        db.commit()
        assert resume.created_at is not None

        db.delete(user)
        db.commit()
        assert db.query(Resume).count() == 0
