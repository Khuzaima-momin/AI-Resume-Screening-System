from sqlalchemy.orm import Session

from app.database.models import ATSResult, Application
from app.ml.ats_engine import ATSEngine


class ATSService:

    @staticmethod
    def process_application(
        db: Session,
        application: Application,
        resume_text: str,
        job_description: str,
    ):

        # Run ATS calculation
        result = ATSEngine.calculate_score(
            resume_text=resume_text,
            job_description=job_description,
        )

        # Save ATS result in database
        ats_result = ATSResult(
            application_id=application.id,
            score=result['ats_score'],
            similarity=result['similarity'],
            matched_skills=','.join(result['matched_skills']),
            missing_skills=','.join(result['missing_skills']),
            recommendation=result['recommendation'],
        )

        db.add(ats_result)
        db.commit()
        db.refresh(ats_result)

        return {
            'application_id': application.id,
            'ats_score': result['ats_score'],
            'similarity': result['similarity'],
            'matched_skills': result['matched_skills'],
            'missing_skills': result['missing_skills'],
            'recommendation': result['recommendation'],
        }