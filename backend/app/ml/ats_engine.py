from app.utils.text_cleaner import TextCleaner
from app.utils.skill_extractor import SkillExtractor

from app.ml.embedding_engine import EmbeddingGenerator
from app.ml.matching_engine import ResumeMatcher
from app.ml.ranking_engine import RankingEngine


class ATSEngine:

    @staticmethod
    def calculate_score(
        resume_text: str,
        job_description: str,
    ):

        # -------------------------
        # Clean text
        # -------------------------

        clean_resume = TextCleaner.clean(resume_text)
        clean_job = TextCleaner.clean(job_description)

        # -------------------------
        # Extract skills
        # -------------------------

        resume_skills = SkillExtractor.extract(
            clean_resume
        )

        job_skills = SkillExtractor.extract(
            clean_job
        )

        # -------------------------
        # Embeddings
        # -------------------------

        resume_embedding = EmbeddingGenerator.encode(
            clean_resume
        )

        job_embedding = EmbeddingGenerator.encode(
            clean_job
        )

        # -------------------------
        # Semantic similarity
        # -------------------------

        similarity = ResumeMatcher.calculate_similarity(
            resume_embedding,
            job_embedding,
        )

        # -------------------------
        # Skill Matching
        # -------------------------

        matched_skills = list(
            set(resume_skills) &
            set(job_skills)
        )

        missing_skills = list(
            set(job_skills) -
            set(resume_skills)
        )

        # -------------------------
        # Final ATS Score
        # -------------------------

        ats_score = RankingEngine.calculate_score(
            similarity=similarity,
            matched=len(matched_skills),
            required=len(job_skills),
        )

        # -------------------------
        # Recommendation
        # -------------------------

        if ats_score >= 85:
            recommendation = "Highly Recommended"

        elif ats_score >= 70:
            recommendation = "Recommended"

        elif ats_score >= 50:
            recommendation = "Consider"

        else:
            recommendation = "Not Recommended"

        return {

            "ats_score": ats_score,

            "similarity": round(
                similarity * 100,
                2,
            ),

            "matched_skills": matched_skills,

            "missing_skills": missing_skills,

            "resume_skills": resume_skills,

            "job_skills": job_skills,

            "recommendation": recommendation,

        }