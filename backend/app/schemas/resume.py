from datetime import datetime
from typing import List, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Base Resume Schema
# ==========================================================

class ResumeBase(BaseModel):
    """
    Shared resume fields.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    file_name: str = Field(
        ...,
        description="Stored resume file name",
        examples=["resume.pdf"],
    )

    extracted_text: str = Field(
        ...,
        description="Extracted resume text",
    )

    uploaded_at: datetime = Field(
        ...,
        description="Resume upload timestamp",
    )


# ==========================================================
# Resume Response
# ==========================================================

class ResumeResponse(ResumeBase):
    """
    Resume returned by the API.
    """

    id: int = Field(
        ...,
        description="Resume ID",
    )

    model_config = ConfigDict(
        from_attributes=True
    )
# ==========================================================
# Resume Summary
# ==========================================================

class ResumeSummary(BaseModel):
    """
    Lightweight resume information used for listings.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    candidate_name: str

    email: Optional[str]

    phone: Optional[str]

    file_name: str

    uploaded_at: datetime


# ==========================================================
# Resume Detail
# ==========================================================

class ResumeDetail(ResumeResponse):
    """
    Complete resume details.
    """

    candidate_name: Optional[str] = Field(
        default=None,
        description="Candidate full name",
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

    cleaned_text: Optional[str] = Field(
        default=None,
        description="Cleaned resume text",
    )

    skills: Optional[List[str]] = Field(
        default_factory=list,
        description="Extracted skills",
    )

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Resume Upload Response
# ==========================================================

class ResumeUploadResponse(BaseModel):
    """
    Response returned immediately after a successful upload.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    resume_id: int

    application_id: int

    file_name: str

    ats_result: dict   
# ==========================================================
# Resume Download
# ==========================================================

class ResumeDownload(BaseModel):
    """
    Resume download information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    path: str = Field(
        ...,
        description="Absolute file path",
    )

    filename: str = Field(
        ...,
        description="Original resume filename",
    )


# ==========================================================
# Resume Search
# ==========================================================

class ResumeSearch(BaseModel):
    """
    Search resumes by keyword.
    """

    keyword: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Search keyword",
        examples=["Python"],
    )


# ==========================================================
# Resume Filter
# ==========================================================

class ResumeFilter(BaseModel):
    """
    Optional resume filters.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    candidate_name: Optional[str] = Field(
        default=None,
        description="Candidate name",
    )

    email: Optional[str] = Field(
        default=None,
        description="Candidate email",
    )

    minimum_score: Optional[float] = Field(
        default=None,
        ge=0,
        le=100,
        description="Minimum ATS score",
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


# ==========================================================
# Resume Statistics
# ==========================================================

class ResumeStatistics(BaseModel):
    """
    Resume processing statistics.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_resumes: int = Field(
        ...,
        description="Total uploaded resumes",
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
# Generic Resume Message
# ==========================================================

class ResumeMessage(BaseModel):
    """
    Generic response for resume operations.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        examples=[
            "Resume processed successfully."
        ],
    )


# ==========================================================
# Resume Delete Response
# ==========================================================

class ResumeDeleteResponse(BaseModel):
    """
    Response after deleting a resume.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        examples=[
            "Resume deleted successfully."
        ],
    )


# ==========================================================
# Resume ID Response
# ==========================================================

class ResumeIDResponse(BaseModel):
    """
    Returns a resume identifier.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int = Field(
        ...,
        description="Resume ID",
    )


# ==========================================================
# Resume Count
# ==========================================================

class ResumeCount(BaseModel):
    """
    Resume count information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    total_resumes: int = Field(
        ...,
        description="Total resumes stored",
    )


# ==========================================================
# Resume Health
# ==========================================================

class ResumeHealth(BaseModel):
    """
    Resume processing health information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    parser_status: str

    embedding_status: str

    ats_status: str

    upload_folder: str

    database_status: str  