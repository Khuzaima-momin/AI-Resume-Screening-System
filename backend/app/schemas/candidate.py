from datetime import datetime
from pydantic import BaseModel


class CandidateListResponse(BaseModel):
    rank: int
    resume_id: int
    candidate_name: str | None
    email: str | None
    file_name: str
    job_id: int
    ats_score: float | None
    recommendation: str | None

    model_config = {
        "from_attributes": True
    }


class CandidateDetailsResponse(BaseModel):
    resume_id: int
    candidate_name: str | None
    email: str | None
    phone: str | None

    file_name: str

    extracted_text: str

    cleaned_text: str | None

    skills: str | None

    ats_score: float | None

    recommendation: str | None

    matched_skills: str | None

    missing_skills: str | None

    uploaded_at: datetime

    model_config = {
        "from_attributes": True
    }