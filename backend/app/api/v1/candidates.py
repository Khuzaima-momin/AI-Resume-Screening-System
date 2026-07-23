from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.database.models import User
from fastapi.responses import FileResponse

from app.services.candidate_service import CandidateService


router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"],
)


@router.get("")
def get_candidates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    return CandidateService.get_all_candidates(
        db=db,
        current_user=current_user,
    )


@router.get("/{resume_id}")
def get_candidate(
    resume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    candidate = CandidateService.get_candidate(
        db=db,
        resume_id=resume_id,
        current_user=current_user,
    )

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found.",
        )

    return candidate

@router.get("/{resume_id}/download")
def download_resume(
    resume_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    file = CandidateService.download_resume(
        db=db,
        resume_id=resume_id,
        current_user=current_user,
    )

    if not file:
        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )

    return FileResponse(
        path=file["path"],
        filename=file["filename"],
        media_type="application/pdf",
    )