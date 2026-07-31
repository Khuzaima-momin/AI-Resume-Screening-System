from app.utils.text_cleaner import TextCleaner
from app.utils.skill_extractor import SkillExtractor

from app.ml.embedding_engine import EmbeddingGenerator
from app.ml.matching_engine import ResumeMatcher
from app.ml.ranking_engine import RankingEngine


class ATSEngine:
    """
    ==========================================================
    Professional ATS Engine

    Processing Pipeline

    1. Clean Resume
    2. Clean Job Description
    3. Extract Skills
    4. Generate Embeddings
    5. Semantic Matching
    6. Keyword Matching
    7. Skill Coverage
    8. Calculate ATS Score
    9. Generate Recommendation
    10. Return Detailed Report
    ==========================================================
    """

    # =====================================================
    # Main ATS Pipeline
    # =====================================================

    @staticmethod
    def calculate_score(
        resume_text: str,
        job_description: str,
    ):

        # =====================================================
        # Input Validation
        # =====================================================

        if not resume_text:

            raise ValueError(
                "Resume text cannot be empty."
            )

        if not job_description:

            raise ValueError(
                "Job description cannot be empty."
            )

        # =====================================================
        # Text Cleaning
        # =====================================================

        clean_resume = TextCleaner.clean(
            resume_text
        )

        clean_job = TextCleaner.clean(
            job_description
        )

        # =====================================================
        # Skill Extraction
        # =====================================================

        resume_skills = SkillExtractor.extract(
            clean_resume
        )

        job_skills = SkillExtractor.extract(
            clean_job
        )

        resume_skill_set = set(resume_skills)

        job_skill_set = set(job_skills)

        # =====================================================
        # Skill Analysis
        # =====================================================

        matched_skills = sorted(

            list(

                resume_skill_set &
                job_skill_set

            )

        )

        missing_skills = sorted(

            list(

                job_skill_set -
                resume_skill_set

            )

        )

        additional_skills = sorted(

            list(

                resume_skill_set -
                job_skill_set

            )

        )
        # =====================================================
        # Embedding Generation
        # =====================================================

        resume_embedding = EmbeddingGenerator.encode(
            clean_resume
        )

        job_embedding = EmbeddingGenerator.encode(
            clean_job
        )

        # =====================================================
        # Semantic Similarity
        # =====================================================

        similarity = ResumeMatcher.calculate_similarity(
            resume_embedding,
            job_embedding,
        )

        similarity_percentage = round(
            similarity * 100,
            2,
        )

        # =====================================================
        # Skill Coverage
        # =====================================================

        total_required_skills = len(job_skills)

        total_matched_skills = len(
            matched_skills
        )

        total_missing_skills = len(
            missing_skills
        )

        if total_required_skills == 0:

            skill_match_percentage = 100.0

        else:

            skill_match_percentage = round(

                (
                    total_matched_skills
                    / total_required_skills
                ) * 100,

                2,

            )

        # =====================================================
        # Final ATS Score
        # =====================================================

        ats_score = RankingEngine.calculate_score(

            similarity=similarity,

            matched=total_matched_skills,

            required=total_required_skills,

        )

        # =====================================================
        # Candidate Strength Level
        # =====================================================

        if ats_score >= 95:

            recommendation = (
                "Excellent Match"
            )

        elif ats_score >= 85:

            recommendation = (
                "Highly Recommended"
            )

        elif ats_score >= 70:

            recommendation = (
                "Recommended"
            )

        elif ats_score >= 55:

            recommendation = (
                "Consider for Interview"
            )

        elif ats_score >= 40:

            recommendation = (
                "Needs Improvement"
            )

        else:

            recommendation = (
                "Not Recommended"
            )

        # =====================================================
        # Improvement Suggestions
        # =====================================================

        suggestions = []

        if total_missing_skills:

            suggestions.append(

                "Add the missing technical skills required for the job."

            )

        if similarity_percentage < 75:

            suggestions.append(

                "Improve resume wording to better match the job description."

            )

        if total_matched_skills < 5:

            suggestions.append(

                "Include more relevant technical skills."

            )

        if ats_score < 60:

            suggestions.append(

                "Tailor your resume specifically for this position."

            ) 
        # =====================================================
        # Detailed ATS Report
        # =====================================================

        report = {

            # ---------------------------------------------
            # Overall Result
            # ---------------------------------------------

            "ats_score": ats_score,

            "recommendation": recommendation,

            # ---------------------------------------------
            # Semantic Matching
            # ---------------------------------------------

            "similarity": similarity_percentage,

            # ---------------------------------------------
            # Skill Statistics
            # ---------------------------------------------

            "skill_match_percentage":
                skill_match_percentage,

            "total_required_skills":
                total_required_skills,

            "matched_skill_count":
                total_matched_skills,

            "missing_skill_count":
                total_missing_skills,

            # ---------------------------------------------
            # Skills
            # ---------------------------------------------

            "matched_skills":
                matched_skills,

            "missing_skills":
                missing_skills,

            "additional_skills":
                additional_skills,

            "resume_skills":
                sorted(resume_skills),

            "job_skills":
                sorted(job_skills),

            # ---------------------------------------------
            # Suggestions
            # ---------------------------------------------

            "suggestions":
                suggestions,

        }

        # =====================================================
        # Return Final ATS Report
        # =====================================================

        return report                   