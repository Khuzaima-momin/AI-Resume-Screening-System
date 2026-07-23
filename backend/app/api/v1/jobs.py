from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user,
)

from app.database.models import User

from app.schemas.job import (
    JobCreate,
    JobResponse,
)

from app.services.job_service import JobService


router = APIRouter(

    prefix="/jobs",

    tags=["Jobs"],

)


@router.post(
    "",
    response_model=JobResponse,
)
def create_job(

    job: JobCreate,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    ),

):

    return JobService.create_job(

        db=db,

        job=job,

        current_user=current_user,

    )


@router.get(
    "",
    response_model=list[JobResponse],
)
def get_jobs(

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    ),

):

    return JobService.get_all_jobs(

        db,

        current_user,

    )


@router.get(
    "/{job_id}",
    response_model=JobResponse,
)
def get_job(

    job_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    ),

):

    job = JobService.get_job(

        db,

        job_id,

        current_user,

    )

    if not job:

        raise HTTPException(

            status_code=404,

            detail="Job not found",

        )

    return job


@router.delete("/{job_id}")
def delete_job(

    job_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    ),

):

    success = JobService.delete_job(

        db,

        job_id,

        current_user,

    )

    if not success:

        raise HTTPException(

            status_code=404,

            detail="Job not found",

        )

    return {

        "message": "Job deleted successfully"

    }