from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Text,
    ForeignKey,
    Float,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


# ==========================
# User Table
# ==========================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(150), nullable=False)

    email = Column(String(255), unique=True, nullable=False, index=True)

    password = Column(String(255), nullable=False)

    role = Column(String(30), default="recruiter")

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    jobs = relationship("Job", back_populates="owner")


# ==========================
# Job Table
# ==========================

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(200), nullable=False)

    company = Column(String(200), nullable=False)

    description = Column(Text)

    required_skills = Column(Text)

    experience = Column(String(100))

    education = Column(String(150))

    owner_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    owner = relationship(
        "User",
        back_populates="jobs",
    )

    applications = relationship(
        "Application",
        back_populates="job",
    )


# ==========================
# Resume Table
# ==========================

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)

    candidate_name = Column(String(150), nullable=True)

    email = Column(String(255), nullable=True)

    phone = Column(String(100), nullable=True)

    file_name = Column(String(255), nullable=False)

    # Original extracted text
    extracted_text = Column(Text, nullable=False)

    # Cleaned text after preprocessing
    cleaned_text = Column(Text)

    # Comma separated skills
    skills = Column(Text)

    # Embedding vector (stored as text for now)
    embedding = Column(Text)

    uploaded_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    applications = relationship(
        "Application",
        back_populates="resume"
    )


# ==========================
# Application Table
# ==========================

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    resume_id = Column(
        Integer,
        ForeignKey("resumes.id"),
        nullable=False
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id"),
        nullable=False
    )

    status = Column(
    String(50),
    default="Pending Review"
)

    applied_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    resume = relationship(
        "Resume",
        back_populates="applications"
    )

    job = relationship(
        "Job",
        back_populates="applications"
    )

    ats_result = relationship(
        "ATSResult",
        back_populates="application",
        uselist=False,
        cascade="all, delete-orphan"
    )    


# ==========================
# ATS Result Table
# ==========================

class ATSResult(Base):
    __tablename__ = "ats_results"

    id = Column(Integer, primary_key=True)

    application_id = Column(
        Integer,
        ForeignKey("applications.id"),
        nullable=False,
        unique=True,
    )

    score = Column(Float, nullable=False)

    similarity = Column(Float)

    matched_skills = Column(Text)

    missing_skills = Column(Text)

    recommendation = Column(Text)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    application = relationship(
        "Application",
        back_populates="ats_result",
    )