import json
import os
import shutil
import uuid

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.models import (
    Resume,
    Job,
    Application,
)

from app.utils.pdf_parser import PDFParser
from app.utils.text_cleaner import TextCleaner
from app.utils.skill_extractor import SkillExtractor
from app.utils.resume_info_extractor import ResumeInfoExtractor

from app.ml.embedding_engine import EmbeddingGenerator
from app.services.ats_service import ATSService


UPLOAD_FOLDER = "uploads"


class ResumeService:

    @staticmethod
    def upload_resume(
        db: Session,
        file,
        job_id: int,
        current_user,
    ):

        # -------------------------
        # Validate file
        # -------------------------

        if file is None:
            raise HTTPException(
                status_code=400,
                detail="No file uploaded."
            )

        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        # -------------------------
        # Check Job Ownership
        # -------------------------

        job = (
            db.query(Job)
            .filter(
                Job.id == job_id,
                Job.owner_id == current_user.id,
            )
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=404,
                detail="Job not found or you do not own this job."
            )

        os.makedirs(
            UPLOAD_FOLDER,
            exist_ok=True,
        )

        unique_filename = (
            f"{uuid.uuid4().hex}_{file.filename}"
        )

        file_path = os.path.join(
            UPLOAD_FOLDER,
            unique_filename,
        )

        try:

            # -------------------------
            # Save PDF
            # -------------------------

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(
                    file.file,
                    buffer,
                )

            # -------------------------
            # Extract Text
            # -------------------------

            extracted_text = PDFParser.extract_text(
                file_path
            )

            if not extracted_text.strip():
                raise HTTPException(
                    status_code=400,
                    detail="No text found inside PDF."
                )

            # -------------------------
            # Clean Text
            # -------------------------

            cleaned_text = TextCleaner.clean(
                extracted_text
            )

            # -------------------------
            # Extract Skills
            # -------------------------

            skills = SkillExtractor.extract(
                cleaned_text
            )

            candidate_info = ResumeInfoExtractor.extract(
    extracted_text
)

            # -------------------------
            # Generate Embedding
            # -------------------------

            embedding = EmbeddingGenerator.encode(
                cleaned_text
            )

            embedding_json = json.dumps(
                embedding.tolist()
            )

            # -------------------------
            # Save Resume
            # -------------------------

            resume = Resume(

    candidate_name=candidate_info["candidate_name"],

    email=candidate_info["email"],

    phone=candidate_info["phone"],

    file_name=unique_filename,

    extracted_text=extracted_text,

    cleaned_text=cleaned_text,

    skills=",".join(skills),

    embedding=embedding_json,

)

            db.add(resume)
            db.commit()
            db.refresh(resume)

            # -------------------------
            # Create Application
            # -------------------------

            application = Application(

                resume_id=resume.id,

                job_id=job.id,

                status="Pending",

            )

            db.add(application)
            db.commit()
            db.refresh(application)

            # -------------------------
            # Run ATS Analysis
            # -------------------------

            ats_result = ATSService.process_application(

                db=db,

                application=application,

                resume_text=cleaned_text,

                job_description=job.description,

            )

            # -------------------------
            # Return Response
            # -------------------------

            return {

                "resume_id": resume.id,

                "application_id": application.id,

                "file_name": resume.file_name,

                "ats_result": ats_result,

            }

        except HTTPException:
            raise

        except Exception as e:

            db.rollback()

            raise HTTPException(
                status_code=500,
                detail=f"Resume processing failed: {str(e)}"
            )