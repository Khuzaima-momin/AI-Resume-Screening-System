from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database.models import (
    Job,
    User,
)

from app.schemas.job import JobCreate

from app.utils.text_cleaner import TextCleaner
from app.utils.skill_extractor import SkillExtractor


class JobService:
    """
    ============================================================
    Professional Job Service

    Responsibilities
    ------------------------------------------------------------

    ✓ Create Job
    ✓ Validate Job
    ✓ Extract Required Skills
    ✓ Prevent Duplicate Jobs
    ✓ Retrieve Jobs
    ✓ Delete Jobs

    ============================================================
    """

    # ============================================================
    # Create Job
    # ============================================================

    @staticmethod
    def create_job(
        db: Session,
        job: JobCreate,
        current_user: User,
    ):

        # =====================================================
        # Validate Title
        # =====================================================

        title = job.title.strip()

        if len(title) < 3:

            raise HTTPException(

                status_code=400,

                detail="Job title is too short."

            )

        # =====================================================
        # Validate Company
        # =====================================================

        company = job.company.strip()

        if len(company) < 2:

            raise HTTPException(

                status_code=400,

                detail="Company name is required."

            )

        # =====================================================
        # Validate Description
        # =====================================================

        if len(job.description.strip()) < 50:

            raise HTTPException(

                status_code=400,

                detail=(
                    "Job description must contain "
                    "at least 50 characters."
                )

            )

        # =====================================================
        # Clean Description
        # =====================================================

        cleaned_description = TextCleaner.clean(

            job.description

        )

        # =====================================================
        # Extract Skills from Description
        # =====================================================

        extracted_skills = SkillExtractor.extract(

            cleaned_description

        )

        # =====================================================
        # Merge Manual + Extracted Skills
        # =====================================================

        all_skills = sorted(

            list(

                set(job.required_skills)

                |

                set(extracted_skills)

            )

        )

        # =====================================================
        # Duplicate Job Check
        # =====================================================

        existing_job = (

            db.query(Job)

            .filter(

                Job.owner_id == current_user.id,

                Job.title == title,

                Job.company == company,

            )

            .first()

        )

        if existing_job:

            raise HTTPException(

                status_code=409,

                detail=(
                    "A similar job already exists."
                )

            )
        # =====================================================
        # Create Job Object
        # =====================================================

        new_job = Job(

            title=title,

            company=company,

            description=cleaned_description,

            required_skills=",".join(all_skills),

            experience=job.experience,

            education=job.education,

            owner_id=current_user.id,

        )

        # =====================================================
        # Save Job
        # =====================================================

        try:

            db.add(new_job)

            db.commit()

            db.refresh(new_job)

        except Exception as e:

            db.rollback()

            raise HTTPException(

                status_code=500,

                detail=f"Unable to create job: {str(e)}"

            )

        # =====================================================
        # Return Created Job
        # =====================================================

        return new_job

    # ============================================================
    # Get All Jobs
    # ============================================================

    @staticmethod
    def get_all_jobs(
        db: Session,
        current_user: User,
    ):

        jobs = (

            db.query(Job)

            .filter(

                Job.owner_id == current_user.id

            )

            .order_by(

                Job.id.desc()

            )

            .all()

        )

        return jobs

    # ============================================================
    # Get Single Job
    # ============================================================

    @staticmethod
    def get_job(
        db: Session,
        job_id: int,
        current_user: User,
    ):

        job = (

            db.query(Job)

            .filter(

                Job.id == job_id,

                Job.owner_id == current_user.id,

            )

            .first()

        )

        if job is None:

            raise HTTPException(

                status_code=404,

                detail="Job not found."

            )

        return job  
    # ============================================================
    # Update Job
    # ============================================================

    @staticmethod
    def update_job(
        db: Session,
        job_id: int,
        job_data: JobCreate,
        current_user: User,
    ):

        job = (

            db.query(Job)

            .filter(

                Job.id == job_id,

                Job.owner_id == current_user.id,

            )

            .first()

        )

        if job is None:

            raise HTTPException(

                status_code=404,

                detail="Job not found."

            )

        # =====================================================
        # Clean Description
        # =====================================================

        cleaned_description = TextCleaner.clean(

            job_data.description

        )

        # =====================================================
        # Extract Skills Automatically
        # =====================================================

        extracted_skills = SkillExtractor.extract(

            cleaned_description

        )

        all_skills = sorted(

            list(

                set(job_data.required_skills)

                |

                set(extracted_skills)

            )

        )

        # =====================================================
        # Update Fields
        # =====================================================

        job.title = job_data.title.strip()

        job.company = job_data.company.strip()

        job.description = cleaned_description

        job.required_skills = ",".join(all_skills)

        job.experience = job_data.experience

        job.education = job_data.education

        try:

            db.commit()

            db.refresh(job)

        except Exception as e:

            db.rollback()

            raise HTTPException(

                status_code=500,

                detail=f"Unable to update job: {str(e)}"

            )

        return job

    # ============================================================
    # Delete Job
    # ============================================================

    @staticmethod
    def delete_job(
        db: Session,
        job_id: int,
        current_user: User,
    ):

        job = (

            db.query(Job)

            .filter(

                Job.id == job_id,

                Job.owner_id == current_user.id,

            )

            .first()

        )

        if job is None:

            raise HTTPException(

                status_code=404,

                detail="Job not found."

            )

        try:

            db.delete(job)

            db.commit()

        except Exception as e:

            db.rollback()

            raise HTTPException(

                status_code=500,

                detail=f"Unable to delete job: {str(e)}"

            )

        return {

            "success": True,

            "message": "Job deleted successfully."

        }

    # ============================================================
    # Job Statistics
    # ============================================================

    @staticmethod
    def get_job_statistics(
        db: Session,
        current_user: User,
    ):

        jobs = (

            db.query(Job)

            .filter(

                Job.owner_id == current_user.id

            )

            .all()

        )

        return {

            "total_jobs": len(jobs),

            "companies": len(

                set(

                    job.company

                    for job in jobs

                )

            ),

            "average_required_skills": round(

                sum(

                    len(job.required_skills.split(","))

                    if job.required_skills

                    else 0

                    for job in jobs

                ) / len(jobs),

                2,

            ) if jobs else 0,

        }          