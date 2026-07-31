import enum

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import (
    relationship,
)

from sqlalchemy.sql import func

from app.database.base import Base


# ==========================================================
# Common Timestamp Mixin
# ==========================================================

class TimestampMixin:
    """
    Provides automatic timestamp fields
    for all database models.
    """

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        index=True,
    )

    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )


# ==========================================================
# User Roles
# ==========================================================

class UserRole(str, enum.Enum):

    RECRUITER = "recruiter"

    ADMIN = "admin"


# ==========================================================
# Application Status
# ==========================================================

class ApplicationStatus(str, enum.Enum):

    PENDING = "Pending Review"

    SHORTLISTED = "Shortlisted"

    INTERVIEW = "Interview"

    HIRED = "Hired"

    REJECTED = "Rejected"


# ==========================================================
# Recommendation Types
# ==========================================================

class RecommendationType(str, enum.Enum):

    HIGHLY_RECOMMENDED = "Highly Recommended"

    RECOMMENDED = "Recommended"

    CONSIDER = "Consider"

    NOT_RECOMMENDED = "Not Recommended"


# ==========================================================
# User Table
# ==========================================================

class User(
    TimestampMixin,
    Base,
):
    """
    Recruiter accounts.
    """

    __tablename__ = "users"

    __table_args__ = (

        Index(
            "idx_user_email",
            "email",
        ),

    )

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    full_name = Column(
        String(150),
        nullable=False,
    )

    email = Column(
        String(255),
        nullable=False,
        unique=True,
        index=True,
    )

    password = Column(
        String(255),
        nullable=False,
    )

    role = Column(
        String(30),
        nullable=False,
        default=UserRole.RECRUITER.value,
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    is_verified = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    verification_token = Column(
        String(255),
        nullable=True,
        index=True,
    )

    verification_token_expires = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    reset_token = Column(
        String(255),
        nullable=True,
        index=True,
    )

    reset_token_expires = Column(
        DateTime(timezone=True),
        nullable=True,
    )
    # ======================================================
    # Relationships
    # ======================================================

    jobs = relationship(
        "Job",
        back_populates="owner",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
        order_by="Job.created_at.desc()",
    )

    def __repr__(self) -> str:
        return (
            f"<User("
            f"id={self.id}, "
            f"email='{self.email}', "
            f"role='{self.role}'"
            f")>"
        )


# ==========================================================
# Job Table
# ==========================================================

class Job(
    TimestampMixin,
    Base,
):
    """
    Job posting created by a recruiter.
    """

    __tablename__ = "jobs"

    __table_args__ = (

        Index(
            "idx_job_owner",
            "owner_id",
        ),

        Index(
            "idx_job_title",
            "title",
        ),

        Index(
            "idx_job_company",
            "company",
        ),

    )

    # ======================================================
    # Primary Key
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # ======================================================
    # Basic Information
    # ======================================================

    title = Column(
        String(200),
        nullable=False,
    )

    company = Column(
        String(200),
        nullable=False,
    )

    description = Column(
        Text,
        nullable=False,
    )

    required_skills = Column(
        Text,
        nullable=True,
    )

    experience = Column(
        String(100),
        nullable=True,
    )

    education = Column(
        String(150),
        nullable=True,
    )

    # ======================================================
    # Foreign Key
    # ======================================================

    owner_id = Column(
        Integer,
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    # ======================================================
    # Relationships
    # ======================================================

    owner = relationship(
        "User",
        back_populates="jobs",
        lazy="joined",
    )

    applications = relationship(
        "Application",
        back_populates="job",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
        order_by="Application.applied_at.desc()",
    )

    def __repr__(self) -> str:

        return (

            f"<Job("

            f"id={self.id}, "

            f"title='{self.title}', "

            f"company='{self.company}'"

            f")>"

        )    
# ==========================================================
# Resume Table
# ==========================================================

class Resume(
    TimestampMixin,
    Base,
):
    """
    Stores candidate resumes along with extracted
    information, cleaned text, embeddings, and
    ATS-related metadata.
    """

    __tablename__ = "resumes"

    __table_args__ = (

        Index(
            "idx_resume_candidate_name",
            "candidate_name",
        ),

        Index(
            "idx_resume_email",
            "email",
        ),

        Index(
            "idx_resume_uploaded_at",
            "created_at",
        ),

    )

    # ======================================================
    # Primary Key
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # ======================================================
    # Candidate Information
    # ======================================================

    candidate_name = Column(
        String(150),
        nullable=True,
    )

    email = Column(
        String(255),
        nullable=True,
        index=True,
    )

    phone = Column(
        String(100),
        nullable=True,
    )

    # ======================================================
    # Resume File Information
    # ======================================================

    file_name = Column(
        String(255),
        nullable=False,
    )

    # ======================================================
    # NLP Pipeline
    # ======================================================

    extracted_text = Column(
        Text,
        nullable=False,
    )

    cleaned_text = Column(
        Text,
        nullable=True,
    )

    skills = Column(
        Text,
        nullable=True,
    )

    embedding = Column(
        Text,
        nullable=True,
    )

    # ======================================================
    # Relationships
    # ======================================================

    applications = relationship(
        "Application",
        back_populates="resume",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
        order_by="Application.applied_at.desc()",
    )

    # ======================================================
    # Object Representation
    # ======================================================

    def __repr__(self) -> str:

        return (

            f"<Resume("

            f"id={self.id}, "

            f"candidate='{self.candidate_name}', "

            f"email='{self.email}'"

            f")>"

        )    
# ==========================================================
# Application Table
# ==========================================================

class Application(
    TimestampMixin,
    Base,
):
    """
    Represents a candidate's application to a
    specific job posting.
    """

    __tablename__ = "applications"

    __table_args__ = (

        Index(
            "idx_application_resume",
            "resume_id",
        ),

        Index(
            "idx_application_job",
            "job_id",
        ),

        Index(
            "idx_application_status",
            "status",
        ),

        Index(
            "idx_application_created",
            "created_at",
        ),

    )

    # ======================================================
    # Primary Key
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # ======================================================
    # Foreign Keys
    # ======================================================

    resume_id = Column(
        Integer,
        ForeignKey(
            "resumes.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    job_id = Column(
        Integer,
        ForeignKey(
            "jobs.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    # ======================================================
    # Application Status
    # ======================================================

    status = Column(
        String(50),
        nullable=False,
        default=ApplicationStatus.PENDING.value,
        index=True,
    )

    # ======================================================
    # Relationships
    # ======================================================

    resume = relationship(
        "Resume",
        back_populates="applications",
        lazy="joined",
    )

    job = relationship(
        "Job",
        back_populates="applications",
        lazy="joined",
    )

    ats_result = relationship(
        "ATSResult",
        back_populates="application",
        uselist=False,
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="joined",
    )

    # ======================================================
    # Object Representation
    # ======================================================

    def __repr__(self) -> str:

        return (

            f"<Application("

            f"id={self.id}, "

            f"job_id={self.job_id}, "

            f"resume_id={self.resume_id}, "

            f"status='{self.status}'"

            f")>"

        )    
# ==========================================================
# ATS Result Table
# ==========================================================

class ATSResult(
    TimestampMixin,
    Base,
):
    """
    Stores the final ATS evaluation generated for
    a candidate's application.

    One Application -> One ATS Result
    """

    __tablename__ = "ats_results"

    __table_args__ = (

        Index(
            "idx_ats_application",
            "application_id",
        ),

        Index(
            "idx_ats_score",
            "score",
        ),

        Index(
            "idx_ats_recommendation",
            "recommendation",
        ),

        Index(
            "idx_ats_created",
            "created_at",
        ),

    )

    # ======================================================
    # Primary Key
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # ======================================================
    # Foreign Key
    # ======================================================

    application_id = Column(
        Integer,
        ForeignKey(
            "applications.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        unique=True,
        index=True,
    )

    # ======================================================
    # ATS Metrics
    # ======================================================

    score = Column(
        Float,
        nullable=False,
    )

    similarity = Column(
        Float,
        nullable=True,
    )

    matched_skills = Column(
        Text,
        nullable=True,
    )

    missing_skills = Column(
        Text,
        nullable=True,
    )

    recommendation = Column(
        String(50),
        nullable=True,
        index=True,
    )

    # ======================================================
    # Relationships
    # ======================================================

    application = relationship(
        "Application",
        back_populates="ats_result",
        lazy="joined",
    )

    # ======================================================
    # Object Representation
    # ======================================================

    def __repr__(self) -> str:

        return (

            f"<ATSResult("

            f"id={self.id}, "

            f"application_id={self.application_id}, "

            f"score={self.score:.2f}, "

            f"recommendation='{self.recommendation}'"

            f")>"

        )


# ==========================================================
# End of Models
# ==========================================================
#
# Entity Relationships
#
# User
#   └── Jobs (1:N)
#
# Job
#   └── Applications (1:N)
#
# Resume
#   └── Applications (1:N)
#
# Application
#   └── ATSResult (1:1)
#
# ==========================================================    