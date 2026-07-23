from sqlalchemy.orm import Session

from app.database.models import Job, User
from app.schemas.job import JobCreate


class JobService:

    @staticmethod
    def create_job(
        db: Session,
        job: JobCreate,
        current_user: User,
    ):

        new_job = Job(

            title=job.title,

            company=job.company,

            description=job.description,

            required_skills=",".join(job.required_skills),

            experience=job.experience,

            education=job.education,

            owner_id=current_user.id,

        )

        db.add(new_job)

        db.commit()

        db.refresh(new_job)

        return new_job

    @staticmethod
    def get_all_jobs(
        db: Session,
        current_user: User,
    ):

        return (

            db.query(Job)

            .filter(
                Job.owner_id == current_user.id
            )

            .all()

        )

    @staticmethod
    def get_job(
        db: Session,
        job_id: int,
        current_user: User,
    ):

        return (

            db.query(Job)

            .filter(
                Job.id == job_id,
                Job.owner_id == current_user.id,
            )

            .first()

        )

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

        if not job:
            return False

        db.delete(job)

        db.commit()

        return True