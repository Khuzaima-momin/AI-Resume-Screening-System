from datetime import datetime
from typing import List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


# ==========================================================
# Base Job Schema
# ==========================================================

class JobBase(BaseModel):
    """
    Shared job fields.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    title: str = Field(
        ...,
        min_length=3,
        max_length=150,
        description="Job title",
        examples=["Senior Python Developer"],
    )

    company: str = Field(
        ...,
        min_length=2,
        max_length=150,
        description="Company name",
        examples=["OpenAI"],
    )

    description: str = Field(
        ...,
        min_length=30,
        description="Complete job description",
    )

    required_skills: List[str] = Field(
        default_factory=list,
        description="Required skills",
        examples=[
            [
                "Python",
                "FastAPI",
                "SQL",
                "Machine Learning"
            ]
        ],
    )

    experience: str = Field(
        ...,
        max_length=100,
        description="Required experience",
        examples=["2+ Years"],
    )

    education: str = Field(
        ...,
        max_length=150,
        description="Education requirement",
        examples=["BS Computer Science"],
    )

    # ==================================================
    # Validators
    # ==================================================

    @field_validator("title")
    @classmethod
    def validate_title(
        cls,
        value: str,
    ):

        return value.strip()

    @field_validator("company")
    @classmethod
    def validate_company(
        cls,
        value: str,
    ):

        return value.strip()

    @field_validator("description")
    @classmethod
    def validate_description(
        cls,
        value: str,
    ):

        value = value.strip()

        if len(value) < 30:

            raise ValueError(
                "Job description is too short."
            )

        return value

    @field_validator("required_skills")
    @classmethod
    def validate_skills(
        cls,
        value: List[str],
    ):

        cleaned = []

        for skill in value:

            skill = skill.strip()

            if skill and skill not in cleaned:

                cleaned.append(skill)

        return cleaned
# ==========================================================
# Job Creation
# ==========================================================

class JobCreate(JobBase):
    """
    Recruiter creates a new job.
    """

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Job Update
# ==========================================================

class JobUpdate(BaseModel):
    """
    Update existing job.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    title: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=150,
    )

    company: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    description: Optional[str] = Field(
        default=None,
        min_length=30,
    )

    required_skills: Optional[List[str]] = None

    experience: Optional[str] = Field(
        default=None,
        max_length=100,
    )

    education: Optional[str] = Field(
        default=None,
        max_length=150,
    )

    # ==================================================
    # Validators
    # ==================================================

    @field_validator("title")
    @classmethod
    def validate_title(
        cls,
        value: Optional[str],
    ):

        if value is None:
            return value

        return value.strip()

    @field_validator("company")
    @classmethod
    def validate_company(
        cls,
        value: Optional[str],
    ):

        if value is None:
            return value

        return value.strip()

    @field_validator("description")
    @classmethod
    def validate_description(
        cls,
        value: Optional[str],
    ):

        if value is None:
            return value

        value = value.strip()

        if len(value) < 30:

            raise ValueError(
                "Job description is too short."
            )

        return value

    @field_validator("required_skills")
    @classmethod
    def validate_skills(
        cls,
        value: Optional[List[str]],
    ):

        if value is None:
            return value

        cleaned = []

        for skill in value:

            skill = skill.strip()

            if skill and skill not in cleaned:

                cleaned.append(skill)

        return cleaned  
# ==========================================================
# Job Response
# ==========================================================

class JobResponse(JobBase):
    """
    Complete job information returned by the API.
    """

    id: int = Field(
        ...,
        description="Job ID",
    )

    required_skills: str = Field(
        ...,
        description="Comma-separated required skills stored in the database.",
    )

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Job Summary
# ==========================================================

class JobSummary(BaseModel):
    """
    Lightweight job information used for job listings.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    title: str

    company: str

    experience: str

    education: str


# ==========================================================
# Job Detail
# ==========================================================

class JobDetail(JobResponse):
    """
    Detailed job information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Job Delete Response
# ==========================================================

class JobDeleteResponse(BaseModel):
    """
    Returned after deleting a job.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        examples=[
            "Job deleted successfully."
        ],
    )      
# ==========================================================
# Job Statistics
# ==========================================================

class JobStatistics(BaseModel):
    """
    Dashboard statistics for a job.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    job_id: int

    total_applications: int = 0

    average_ats_score: float = 0.0

    highest_ats_score: float = 0.0

    lowest_ats_score: float = 0.0


# ==========================================================
# Job Search
# ==========================================================

class JobSearch(BaseModel):
    """
    Search jobs by keyword.
    """

    keyword: str = Field(
        ...,
        min_length=1,
        max_length=100,
        examples=["Python"],
    )


# ==========================================================
# Job Filter
# ==========================================================

class JobFilter(BaseModel):
    """
    Optional filters for job listing.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    company: Optional[str] = None

    experience: Optional[str] = None

    education: Optional[str] = None


# ==========================================================
# Generic Job Message
# ==========================================================

class JobMessage(BaseModel):
    """
    Standard response after a job operation.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        examples=[
            "Operation completed successfully."
        ],
    )


# ==========================================================
# Job ID Response
# ==========================================================

class JobIDResponse(BaseModel):
    """
    Returns the created or requested job ID.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int


# ==========================================================
# Job Count Response
# ==========================================================

class JobCount(BaseModel):
    """
    Total number of recruiter jobs.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_jobs: int


# ==========================================================
# Recruiter Job Dashboard
# ==========================================================

class RecruiterJobDashboard(BaseModel):
    """
    Dashboard summary for recruiter jobs.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_jobs: int

    total_candidates: int

    average_ats_score: float

    highest_ats_score: float

    lowest_ats_score: float    