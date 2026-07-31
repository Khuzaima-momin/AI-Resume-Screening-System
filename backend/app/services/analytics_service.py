from sqlalchemy import func
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database.models import (
    Job,
    Application,
    ATSResult,
)


class AnalyticsService:
    """
    ==========================================================
    Professional Recruiter Analytics Service

    Dashboard Includes

    ✓ Total Jobs
    ✓ Total Candidates
    ✓ ATS Statistics
    ✓ Recommendation Breakdown
    ✓ Candidate Quality
    ✓ Hiring Funnel
    ✓ Performance Metrics

    ==========================================================
    """

    # ==========================================================
    # Recruiter Dashboard
    # ==========================================================

    @staticmethod
    def get_dashboard(
        db: Session,
        current_user,
    ):

        try:

            # ==================================================
            # Total Jobs
            # ==================================================

            total_jobs = (

                db.query(Job)

                .filter(

                    Job.owner_id == current_user.id

                )

                .count()

            )

            # ==================================================
            # Recruiter's Applications
            # ==================================================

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

            total_candidates = len(
                application_ids
            )

            # ==================================================
            # ATS Results
            # ==================================================

            ats_results = (

                db.query(ATSResult)

                .filter(

                    ATSResult.application_id.in_(

                        application_ids

                    )

                )

                .all()

            )

            scores = [

                ats.score

                for ats in ats_results

            ]
            # ==================================================
            # Basic ATS Statistics
            # ==================================================

            if scores:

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

            # ==================================================
            # Candidate Quality Categories
            # ==================================================

            excellent_candidates = len(

                [

                    score

                    for score in scores

                    if score >= 90

                ]

            )

            recommended_candidates = len(

                [

                    score

                    for score in scores

                    if 70 <= score < 90

                ]

            )

            average_candidates = len(

                [

                    score

                    for score in scores

                    if 50 <= score < 70

                ]

            )

            weak_candidates = len(

                [

                    score

                    for score in scores

                    if score < 50

                ]

            )

            # ==================================================
            # Hiring Funnel
            # ==================================================

            shortlisted_candidates = len(

                [

                    score

                    for score in scores

                    if score >= 70

                ]

            )

            rejected_candidates = len(

                [

                    score

                    for score in scores

                    if score < 50

                ]

            )

            interview_candidates = len(

                [

                    score

                    for score in scores

                    if score >= 85

                ]

            )

            # ==================================================
            # Success Rate
            # ==================================================

            if total_candidates > 0:

                success_rate = round(

                    (

                        shortlisted_candidates

                        /

                        total_candidates

                    )

                    * 100,

                    2,

                )

            else:

                success_rate = 0

            # ==================================================
            # Recommendation Breakdown
            # ==================================================

            recommendations = (

                db.query(

                    ATSResult.recommendation,

                    func.count(

                        ATSResult.id

                    )

                )

                .join(

                    Application,

                    ATSResult.application_id

                    ==

                    Application.id,

                )

                .join(

                    Job,

                    Application.job_id

                    ==

                    Job.id,

                )

                .filter(

                    Job.owner_id

                    ==

                    current_user.id

                )

                .group_by(

                    ATSResult.recommendation

                )

                .all()

            )            
            # ==================================================
            # Recommendation Breakdown Dictionary
            # ==================================================

            recommendation_breakdown = {

                recommendation: count

                for recommendation, count in recommendations

            }

            # ==================================================
            # Recommendation Percentages
            # ==================================================

            recommendation_percentages = {}

            if total_candidates > 0:

                for recommendation, count in recommendations:

                    recommendation_percentages[recommendation] = round(

                        (count / total_candidates) * 100,

                        2,

                    )

            # ==================================================
            # ATS Distribution
            # ==================================================

            ats_distribution = {

                "90-100": len(

                    [

                        score

                        for score in scores

                        if score >= 90

                    ]

                ),

                "80-89": len(

                    [

                        score

                        for score in scores

                        if 80 <= score < 90

                    ]

                ),

                "70-79": len(

                    [

                        score

                        for score in scores

                        if 70 <= score < 80

                    ]

                ),

                "60-69": len(

                    [

                        score

                        for score in scores

                        if 60 <= score < 70

                    ]

                ),

                "50-59": len(

                    [

                        score

                        for score in scores

                        if 50 <= score < 60

                    ]

                ),

                "Below 50": len(

                    [

                        score

                        for score in scores

                        if score < 50

                    ]

                ),

            }

            # ==================================================
            # Dashboard Summary
            # ==================================================

            dashboard_summary = {

                "excellent_candidates":

                    excellent_candidates,

                "recommended_candidates":

                    recommended_candidates,

                "average_candidates":

                    average_candidates,

                "weak_candidates":

                    weak_candidates,

                "shortlisted_candidates":

                    shortlisted_candidates,

                "interview_ready_candidates":

                    interview_candidates,

                "rejected_candidates":

                    rejected_candidates,

                "success_rate":

                    success_rate,

            }       
            # ==================================================
            # Recruiter Insights
            # ==================================================

            recruiter_insights = []

            if total_jobs == 0:

                recruiter_insights.append(
                    "Create your first job posting to begin receiving applications."
                )

            if total_candidates == 0:

                recruiter_insights.append(
                    "No candidates have applied yet."
                )

            if interview_candidates > 0:

                recruiter_insights.append(
                    f"{interview_candidates} candidate(s) are interview-ready."
                )

            if success_rate >= 70:

                recruiter_insights.append(
                    "Your job descriptions are attracting highly relevant candidates."
                )

            elif success_rate >= 50:

                recruiter_insights.append(
                    "Candidate quality is satisfactory, but could be improved."
                )

            elif total_candidates > 0:

                recruiter_insights.append(
                    "Consider improving the job description to attract stronger candidates."
                )

            # ==================================================
            # Dashboard Response
            # ==================================================

            return {

                # ---------------------------------------------
                # Basic Statistics
                # ---------------------------------------------

                "total_jobs": total_jobs,

                "total_candidates": total_candidates,

                # ---------------------------------------------
                # ATS Statistics
                # ---------------------------------------------

                "average_ats_score": average_score,

                "highest_ats_score": highest_score,

                "lowest_ats_score": lowest_score,

                # ---------------------------------------------
                # Recommendation Analytics
                # ---------------------------------------------

                "recommendation_breakdown":
                    recommendation_breakdown,

                "recommendation_percentages":
                    recommendation_percentages,

                # ---------------------------------------------
                # Candidate Analytics
                # ---------------------------------------------

                "dashboard_summary":
                    dashboard_summary,

                # ---------------------------------------------
                # ATS Distribution
                # ---------------------------------------------

                "ats_distribution":
                    ats_distribution,

                # ---------------------------------------------
                # Recruiter Insights
                # ---------------------------------------------

                "recruiter_insights":
                    recruiter_insights,

            }

        # ==================================================
        # Error Handling
        # ==================================================

        except Exception as e:

            raise HTTPException(

                status_code=500,

                detail=f"Unable to load dashboard analytics: {str(e)}"

            )                 