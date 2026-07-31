from datetime import datetime
from typing import List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Base Candidate Schema
# ==========================================================

class CandidateBase(BaseModel):
    """
    Shared candidate information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    resume_id: int = Field(
        ...,
        description="Resume ID",
    )

    candidate_name: Optional[str] = Field(
        default=None,
        description="Candidate full name",
        examples=["John Doe"],
    )

    email: Optional[str] = Field(
        default=None,
        description="Candidate email",
        examples=["john@example.com"],
    )

    phone: Optional[str] = Field(
        default=None,
        description="Candidate phone number",
        examples=["+923001234567"],
    )

    file_name: str = Field(
        ...,
        description="Stored resume filename",
    )


# ==========================================================
# Candidate List Response
# ==========================================================

class CandidateListResponse(CandidateBase):
    """
    Candidate information shown in recruiter dashboard.
    """

    rank: int = Field(
        ...,
        description="Candidate ranking",
    )

    job_id: int = Field(
        ...,
        description="Applied job ID",
    )

    ats_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="ATS score",
    )

    recommendation: Optional[str] = Field(
        default=None,
        description="ATS recommendation",
    )

    model_config = ConfigDict(
        from_attributes=True
    )
    # ==========================================================
# Candidate Details Response
# ==========================================================

class CandidateDetailsResponse(CandidateBase):
    """
    Complete candidate information returned by the API.
    """

    extracted_text: str = Field(
        ...,
        description="Original extracted resume text",
    )

    cleaned_text: Optional[str] = Field(
        default=None,
        description="Cleaned resume text",
    )

    skills: List[str] = Field(
        default_factory=list,
        description="Extracted candidate skills",
    )

    ats_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="ATS score",
    )

    recommendation: Optional[str] = Field(
        default=None,
        description="ATS recommendation",
    )

    matched_skills: List[str] = Field(
        default_factory=list,
        description="Skills matching the job requirements",
    )

    missing_skills: List[str] = Field(
        default_factory=list,
        description="Required skills missing from the resume",
    )

    uploaded_at: datetime = Field(
        ...,
        description="Resume upload date",
    )

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Candidate Summary
# ==========================================================

class CandidateSummary(BaseModel):
    """
    Lightweight candidate information for tables.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    resume_id: int

    candidate_name: Optional[str]

    email: Optional[str]

    ats_score: Optional[float]

    recommendation: Optional[str]


# ==========================================================
# Candidate Ranking
# ==========================================================

class CandidateRanking(BaseModel):
    """
    Candidate ranking information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    rank: int

    resume_id: int

    candidate_name: Optional[str]

    ats_score: float

    recommendation: Optional[str]
# ==========================================================
# Candidate Search
# ==========================================================

class CandidateSearch(BaseModel):
    """
    Search candidates by keyword.
    """

    keyword: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Search keyword",
        examples=["Python"],
    )


# ==========================================================
# Candidate Filter
# ==========================================================

class CandidateFilter(BaseModel):
    """
    Optional candidate filters.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    candidate_name: Optional[str] = Field(
        default=None,
        description="Candidate full name",
    )

    email: Optional[str] = Field(
        default=None,
        description="Candidate email",
    )

    recommendation: Optional[str] = Field(
        default=None,
        description="ATS recommendation",
        examples=[
            "Highly Recommended",
            "Recommended",
            "Consider",
            "Not Recommended",
        ],
    )

    minimum_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="Minimum ATS score",
    )

    maximum_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="Maximum ATS score",
    )

    job_id: Optional[int] = Field(
        default=None,
        description="Filter candidates by job ID",
    )


# ==========================================================
# Candidate Statistics
# ==========================================================

class CandidateStatistics(BaseModel):
    """
    Candidate analytics used in dashboard.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_candidates: int = Field(
        ...,
        description="Total candidates",
    )

    average_ats_score: float = Field(
        ...,
        description="Average ATS score",
    )

    highest_ats_score: float = Field(
        ...,
        description="Highest ATS score",
    )

    lowest_ats_score: float = Field(
        ...,
        description="Lowest ATS score",
    )


# ==========================================================
# Candidate Resume Download
# ==========================================================

class CandidateDownloadResponse(BaseModel):
    """
    Resume download information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    path: str = Field(
        ...,
        description="Absolute resume file path",
    )

    filename: str = Field(
        ...,
        description="Resume filename",
    )    
# ==========================================================
# Candidate Message
# ==========================================================

class CandidateMessage(BaseModel):
    """
    Standard response for candidate-related operations.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        description="Operation result message",
        examples=[
            "Candidate retrieved successfully."
        ],
    )


# ==========================================================
# Candidate Count
# ==========================================================

class CandidateCount(BaseModel):
    """
    Total candidate count.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_candidates: int = Field(
        ...,
        description="Total number of candidates",
    )


# ==========================================================
# Candidate Comparison
# ==========================================================

class CandidateComparison(BaseModel):
    """
    Used for comparing two or more candidates.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    resume_id: int

    candidate_name: Optional[str]

    ats_score: Optional[float]

    recommendation: Optional[str]

    matched_skills: List[str] = Field(
        default_factory=list,
    )

    missing_skills: List[str] = Field(
        default_factory=list,
    )


# ==========================================================
# Candidate Health
# ==========================================================

class CandidateHealth(BaseModel):
    """
    Candidate module health information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    database_status: str

    ats_status: str

    resume_status: str


# ==========================================================
# Candidate ID Response
# ==========================================================

class CandidateIDResponse(BaseModel):
    """
    Returns candidate resume identifier.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    resume_id: int


# ==========================================================
# Candidate ATS Result
# ==========================================================

class CandidateATSResult(BaseModel):
    """
    ATS evaluation summary for a candidate.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    ats_score: float = Field(
        ...,
        ge=0,
        le=100,
    )

    recommendation: str

    matched_skills: List[str] = Field(
        default_factory=list,
    )

    missing_skills: List[str] = Field(
        default_factory=list,
    )


# ==========================================================
# Candidate Dashboard Card
# ==========================================================

class CandidateDashboardCard(BaseModel):
    """
    Dashboard card information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_candidates: int

    shortlisted_candidates: int

    average_ats_score: float

    highest_ats_score: float    