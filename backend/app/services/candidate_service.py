import os
from pathlib import Path

from sqlalchemy.orm import Session

from app.database.models import (
    Resume,
    Application,
    ATSResult,
    Job,
)


class CandidateService:

    # =====================================================
    # Get All Candidates
    # =====================================================

    @staticmethod
    def get_all_candidates(
        db: Session,
        current_user,
    ):

        candidates = (
            db.query(
                Resume,
                Application,
                ATSResult,
                Job,
            )
            .join(
                Application,
                Resume.id == Application.resume_id,
            )
            .join(
                ATSResult,
                Application.id == ATSResult.application_id,
            )
            .join(
                Job,
                Application.job_id == Job.id,
            )
            .filter(
                Job.owner_id == current_user.id,
            )
            .all()
        )

        result = []

        for resume, application, ats, job in candidates:

            result.append({

                "resume_id": resume.id,

                "candidate_name": resume.candidate_name,

                "email": resume.email,

                "file_name": resume.file_name,

                "job_id": job.id,

                "job_title": job.title,

                "ats_score": ats.score,

                "recommendation": ats.recommendation,

            })

        result.sort(

            key=lambda x: x["ats_score"],

            reverse=True,

        )

        for index, candidate in enumerate(result):

            candidate["rank"] = index + 1

        return result

    # =====================================================
    # Get Single Candidate
    # =====================================================

    @staticmethod
    def get_candidate(
        db: Session,
        resume_id: int,
        current_user,
    ):

        data = (
            db.query(
                Resume,
                Application,
                ATSResult,
                Job,
            )
            .join(
                Application,
                Resume.id == Application.resume_id,
            )
            .join(
                ATSResult,
                Application.id == ATSResult.application_id,
            )
            .join(
                Job,
                Application.job_id == Job.id,
            )
            .filter(
                Resume.id == resume_id,
                Job.owner_id == current_user.id,
            )
            .first()
        )

        if not data:
            return None

        resume, application, ats, job = data

        return {

            "resume_id": resume.id,

            "candidate_name": resume.candidate_name,

            "email": resume.email,

            "phone": resume.phone,

            "file_name": resume.file_name,

            "resume_text": resume.extracted_text,

            "skills": (
                resume.skills.split(",")
                if resume.skills
                else []
            ),

            "job": {

                "id": job.id,

                "title": job.title,

                "company": job.company,

            },

            "ats": {

                "score": ats.score,

                "similarity": ats.similarity,

                "matched_skills": (
                    ats.matched_skills.split(",")
                    if ats.matched_skills
                    else []
                ),

                "missing_skills": (
                    ats.missing_skills.split(",")
                    if ats.missing_skills
                    else []
                ),

                "recommendation": ats.recommendation,

            },

            "uploaded_at": resume.uploaded_at,

            "applied_at": application.applied_at,

        }
    


    # =====================================================
    # Download Original Resume
    # =====================================================

    @staticmethod
    def download_resume(
        db: Session,
        resume_id: int,
        current_user,
    ):

        data = (
            db.query(
                Resume,
                Application,
                Job,
            )
            .join(
                Application,
                Resume.id == Application.resume_id,
            )
            .join(
                Job,
                Application.job_id == Job.id,
            )
            .filter(
                Resume.id == resume_id,
                Job.owner_id == current_user.id,
            )
            .first()
        )

        if not data:
            return None

        resume, application, job = data

        # -------------------------------------------------
        # Absolute project path
        # -------------------------------------------------

        BASE_DIR = Path(__file__).resolve().parents[2]

        upload_folder = BASE_DIR / "uploads"

        file_path = upload_folder / resume.file_name

        print("=" * 60)
        print("DOWNLOAD DEBUG")
        print("Project Folder :", BASE_DIR)
        print("Upload Folder  :", upload_folder)
        print("Database File  :", resume.file_name)
        print("Looking For    :", file_path)
        print("Exists?        :", file_path.exists())
        print("=" * 60)

        if not file_path.exists():
            return None

        return {

            "path": str(file_path),

            "filename": resume.file_name,

        }    