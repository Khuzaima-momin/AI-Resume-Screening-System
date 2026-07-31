import os
from pathlib import Path

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.models import (
    Resume,
    Application,
    ATSResult,
    Job,
)


class CandidateService:
    """
    ==========================================================
    Professional Candidate Management Service

    Features

    ✓ Candidate Ranking
    ✓ Candidate Details
    ✓ Resume Download
    ✓ Recruiter Ownership Validation
    ✓ Production Error Handling
    ✓ Professional Architecture

    NOTE:
    Response structure is intentionally preserved to avoid
    breaking the frontend.
    ==========================================================
    """

    # ==========================================================
    # Get All Candidates
    # ==========================================================

    @staticmethod
    def get_all_candidates(
        db: Session,
        current_user,
    ):

        try:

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

                    Job.owner_id == current_user.id

                )

                .all()

            )

            result = []

            # ==================================================
            # Build Candidate List
            # ==================================================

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

            # ==================================================
            # Sort by ATS Score
            # ==================================================

            result.sort(

                key=lambda candidate: (

                    candidate["ats_score"],

                    candidate["candidate_name"]

                ),

                reverse=True,

            )

            # ==================================================
            # Ranking
            # ==================================================

            for index, candidate in enumerate(result):

                candidate["rank"] = index + 1

            return result

        except Exception as e:

            raise HTTPException(

                status_code=500,

                detail=f"Unable to load candidates: {str(e)}"

            )

    # ==========================================================
    # Get Single Candidate
    # ==========================================================

    @staticmethod
    def get_candidate(
        db: Session,
        resume_id: int,
        current_user,
    ):

        try:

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

            if data is None:

                return None

            resume, application, ats, job = data
            # ==================================================
            # Candidate Response
            # ==================================================

            skills = []

            if resume.skills:

                skills = [

                    skill.strip()

                    for skill in resume.skills.split(",")

                    if skill.strip()

                ]

            matched_skills = []

            if ats.matched_skills:

                matched_skills = [

                    skill.strip()

                    for skill in ats.matched_skills.split(",")

                    if skill.strip()

                ]

            missing_skills = []

            if ats.missing_skills:

                missing_skills = [

                    skill.strip()

                    for skill in ats.missing_skills.split(",")

                    if skill.strip()

                ]

            return {

                # ------------------------------------------
                # Candidate Information
                # ------------------------------------------

                "resume_id": resume.id,

                "candidate_name": resume.candidate_name,

                "email": resume.email,

                "phone": resume.phone,

                "file_name": resume.file_name,

                "resume_text": resume.extracted_text,

                "skills": skills,

                # ------------------------------------------
                # Job Information
                # ------------------------------------------

                "job": {

                    "id": job.id,

                    "title": job.title,

                    "company": job.company,

                },

                # ------------------------------------------
                # ATS Analysis
                # ------------------------------------------

                "ats": {

                    "score": ats.score,

                    "similarity": ats.similarity,

                    "matched_skills": matched_skills,

                    "missing_skills": missing_skills,

                    "recommendation": ats.recommendation,

                },

                # ------------------------------------------
                # Timeline
                # ------------------------------------------

                "uploaded_at": resume.uploaded_at,

                "applied_at": application.applied_at,

            }

        except Exception as e:

            raise HTTPException(

                status_code=500,

                detail=f"Unable to load candidate details: {str(e)}"

            )

    # ==========================================================
    # Download Original Resume
    # ==========================================================

    @staticmethod
    def download_resume(
        db: Session,
        resume_id: int,
        current_user,
    ):

        try:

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

            if data is None:

                return None

            resume, application, job = data
            # ==================================================
            # Project Paths
            # ==================================================

            BASE_DIR = Path(__file__).resolve().parents[2]

            upload_folder = BASE_DIR / "uploads"

            file_path = upload_folder / resume.file_name

            # ==================================================
            # Validate Resume File
            # ==================================================

            if not file_path.exists():

                return None

            if not file_path.is_file():

                return None

            if os.path.getsize(file_path) == 0:

                return None

            # ==================================================
            # Return Download Information
            # ==================================================

            return {

                "path": str(file_path),

                "filename": resume.file_name,

            }

        except Exception as e:

            raise HTTPException(

                status_code=500,

                detail=f"Unable to download resume: {str(e)}"

            )                        