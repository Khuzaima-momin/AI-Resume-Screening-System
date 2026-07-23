from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import UploadFile
from fastapi import Form

from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user,
)

from app.database.models import User

from app.services.resume_service import ResumeService


router = APIRouter(
    prefix="/resume",
    tags=["Resume"],
)


@router.post(
    "/upload",
    summary="Upload Resume and Run ATS Analysis",
)
def upload_resume(

    job_id: int = Form(...),

    file: UploadFile = File(...),

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):
    """
    Upload a resume PDF for a specific job.

    Steps:
    - Save PDF
    - Extract text
    - Clean text
    - Extract skills
    - Generate embedding
    - Create application
    - Run ATS analysis
    - Save ATS result
    """

    return ResumeService.upload_resume(
        db=db,
        file=file,
        job_id=job_id,
        current_user=current_user,
    )