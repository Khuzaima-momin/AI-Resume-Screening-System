import json
import logging
import shutil
import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.database.models import (
    Application,
    Job,
    Resume,
)

from app.ml.embedding_engine import EmbeddingGenerator

from app.services.ats_service import ATSService

from app.utils.pdf_parser import PDFParser
from app.utils.resume_info_extractor import (
    ResumeInfoExtractor,
)
from app.utils.skill_extractor import SkillExtractor
from app.utils.text_cleaner import TextCleaner


# ==========================================================
# Logging
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# Upload Configuration
# ==========================================================

BASE_DIR = Path(__file__).resolve().parents[2]

UPLOAD_FOLDER = BASE_DIR / "uploads"

UPLOAD_FOLDER.mkdir(
    parents=True,
    exist_ok=True,
)

ALLOWED_EXTENSIONS = {
    ".pdf",
}

MINIMUM_RESUME_TEXT_LENGTH = 100


# ==========================================================
# Resume Service
# ==========================================================

class ResumeService:
    """
    Handles the complete resume processing pipeline.

    Pipeline
    --------
    1. Validate uploaded file

    2. Verify recruiter owns the job

    3. Save uploaded PDF

    4. Extract text

    5. Clean text

    6. Extract candidate information

    7. Extract skills

    8. Generate embedding

    9. Store resume

    10. Create application

    11. Execute ATS pipeline

    12. Return complete result
    """

    # ======================================================
    # Upload Resume
    # ======================================================

    @staticmethod
    def upload_resume(
        db: Session,
        file: UploadFile,
        job_id: int,
        current_user,
    ):

        logger.info(
            "Resume upload started | recruiter_id=%s | job_id=%s",
            current_user.id,
            job_id,
        )

        # ==================================================
        # Validate Uploaded File
        # ==================================================

        if file is None:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No file uploaded.",
            )

        if not file.filename:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid uploaded file.",
            )

        extension = (
            Path(file.filename)
            .suffix
            .lower()
        )

        if extension not in ALLOWED_EXTENSIONS:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only PDF files are supported.",
            )

        logger.info(
            "Uploaded file validated successfully."
        )

        # ==================================================
        # Verify Job Ownership
        # ==================================================

        job = (

            db.query(Job)

            .filter(

                Job.id == job_id,

                Job.owner_id == current_user.id,

            )

            .first()

        )

        if job is None:

            logger.warning(
                "Recruiter attempted to upload "
                "resume for unauthorized job."
            )

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Job not found or access denied.",
            )

        logger.info(
            "Job ownership verified successfully."
        )
        # ==================================================
        # Generate Secure File Name
        # ==================================================

        unique_filename = (
            f"{uuid.uuid4().hex}{extension}"
        )

        file_path = (
            UPLOAD_FOLDER / unique_filename
        )

        logger.info(
            "Generated unique filename: %s",
            unique_filename,
        )

        try:

            # ==============================================
            # Save Uploaded File
            # ==============================================

            with file_path.open("wb") as buffer:

                shutil.copyfileobj(
                    file.file,
                    buffer,
                )

            logger.info(
                "Resume saved successfully: %s",
                file_path,
            )

            # ==============================================
            # Extract Resume Text
            # ==============================================

            extracted_text = PDFParser.extract_text(
                str(file_path)
            )

            if not extracted_text:

                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        "Unable to extract text from the uploaded PDF."
                    ),
                )

            extracted_text = extracted_text.strip()

            # ==============================================
            # Validate Extracted Content
            # ==============================================

            if (
                len(extracted_text)
                < MINIMUM_RESUME_TEXT_LENGTH
            ):

                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        "Resume contains insufficient readable text."
                    ),
                )

            logger.info(
                "PDF text extracted successfully."
            )

            # ==============================================
            # Clean Resume Text
            # ==============================================

            cleaned_text = TextCleaner.clean(
                extracted_text
            )

            logger.info(
                "Resume text cleaned successfully."
            )

            # ==============================================
            # Extract Candidate Information
            # ==============================================

            candidate_info = (
                ResumeInfoExtractor.extract(
                    extracted_text
                )
            )

            logger.info(
                "Candidate information extracted."
            )

            # ==============================================
            # Extract Skills
            # ==============================================

            extracted_skills = (
                SkillExtractor.extract(
                    cleaned_text
                )
            )

            extracted_skills = sorted(
                set(extracted_skills)
            )

            logger.info(
                "Detected %s skills.",
                len(extracted_skills),
            )        