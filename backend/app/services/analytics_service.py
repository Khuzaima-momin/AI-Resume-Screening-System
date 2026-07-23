from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.models import (
    Job,
    Application,
    ATSResult,
)


class AnalyticsService:

    @staticmethod
    def get_dashboard(
        db: Session,
        current_user,
    ):

        # -------------------------
        # Total Jobs
        # -------------------------

        total_jobs = (
            db.query(Job)
            .filter(
                Job.owner_id == current_user.id
            )
            .count()
        )

        # -------------------------
        # Recruiter's Applications
        # -------------------------

        applications = (
            db.query(Application)
            .join(
                Job,
                Application.job_id == Job.id,
            )
            .filter(
                Job.owner_id == current_user.id
            )
            .all()
        )

        application_ids = [
            application.id
            for application in applications
        ]

        total_candidates = len(application_ids)

        # -------------------------
        # ATS Results
        # -------------------------

        ats_results = (
            db.query(ATSResult)
            .filter(
                ATSResult.application_id.in_(application_ids)
            )
            .all()
        )

        if ats_results:

            scores = [
                ats.score
                for ats in ats_results
            ]

            average_score = round(
                sum(scores) / len(scores),
                2,
            )

            highest_score = max(scores)

            lowest_score = min(scores)

        else:

            average_score = 0

            highest_score = 0

            lowest_score = 0

        # -------------------------
        # Recommendation Breakdown
        # -------------------------

        recommendations = (
            db.query(
                ATSResult.recommendation,
                func.count(
                    ATSResult.id
                ),
            )
            .join(
                Application,
                ATSResult.application_id == Application.id,
            )
            .join(
                Job,
                Application.job_id == Job.id,
            )
            .filter(
                Job.owner_id == current_user.id
            )
            .group_by(
                ATSResult.recommendation
            )
            .all()
        )

        recommendation_breakdown = {

            recommendation: count

            for recommendation, count in recommendations

        }

        # -------------------------
        # Return Dashboard
        # -------------------------

        return {

            "total_jobs": total_jobs,

            "total_candidates": total_candidates,

            "average_ats_score": average_score,

            "highest_ats_score": highest_score,

            "lowest_ats_score": lowest_score,

            "recommendation_breakdown": recommendation_breakdown,

        }