from typing import Optional

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class ResumeMatcher:
    """
    ============================================================
    Professional Resume Matching Engine

    Features
    ------------------------------------------------------------
    ✓ Cosine Similarity
    ✓ Input Validation
    ✓ Automatic Vector Conversion
    ✓ Safe Error Handling
    ✓ Similarity Percentage
    ✓ Match Level Classification
    ✓ Future Ready for Hybrid Matching
    ============================================================
    """

    # ============================================================
    # Convert Any Embedding to NumPy
    # ============================================================

    @staticmethod
    def _to_numpy(vector):

        if vector is None:
            return None

        if isinstance(vector, np.ndarray):
            return vector

        return np.asarray(vector)

    # ============================================================
    # Validate Embeddings
    # ============================================================

    @staticmethod
    def _validate(
        resume_embedding,
        job_embedding,
    ):

        if resume_embedding is None:
            return False

        if job_embedding is None:
            return False

        if len(resume_embedding) == 0:
            return False

        if len(job_embedding) == 0:
            return False

        return True
    # ============================================================
    # Calculate Cosine Similarity
    # ============================================================

    @classmethod
    def calculate_similarity(
        cls,
        resume_embedding,
        job_embedding,
    ) -> float:
        """
        Calculate semantic similarity between
        resume and job embeddings.

        Returns
        -------
        float
            Similarity score between 0.0 and 1.0
        """

        try:

            # ---------------------------------------------
            # Validate Inputs
            # ---------------------------------------------

            if not cls._validate(
                resume_embedding,
                job_embedding,
            ):
                return 0.0

            # ---------------------------------------------
            # Convert to NumPy Arrays
            # ---------------------------------------------

            resume_embedding = cls._to_numpy(
                resume_embedding
            )

            job_embedding = cls._to_numpy(
                job_embedding
            )

            # ---------------------------------------------
            # Reshape for sklearn
            # ---------------------------------------------

            resume_embedding = resume_embedding.reshape(
                1,
                -1,
            )

            job_embedding = job_embedding.reshape(
                1,
                -1,
            )

            # ---------------------------------------------
            # Calculate Cosine Similarity
            # ---------------------------------------------

            similarity = cosine_similarity(

                resume_embedding,

                job_embedding,

            )[0][0]

            # ---------------------------------------------
            # Prevent Invalid Values
            # ---------------------------------------------

            similarity = max(
                0.0,
                min(
                    float(similarity),
                    1.0,
                ),
            )

            return round(
                similarity,
                4,
            )

        except Exception:

            return 0.0    
    # ============================================================
    # Similarity Percentage
    # ============================================================

    @classmethod
    def similarity_percentage(
        cls,
        resume_embedding,
        job_embedding,
    ) -> float:
        """
        Returns similarity as a percentage (0-100).
        """

        similarity = cls.calculate_similarity(
            resume_embedding,
            job_embedding,
        )

        return round(
            similarity * 100,
            2,
        )

    # ============================================================
    # Match Level
    # ============================================================

    @classmethod
    def match_level(
        cls,
        similarity: float,
    ) -> str:
        """
        Returns a recruiter-friendly match level.
        """

        percentage = similarity * 100

        if percentage >= 95:

            return "Excellent Match"

        elif percentage >= 85:

            return "Very Strong Match"

        elif percentage >= 75:

            return "Strong Match"

        elif percentage >= 60:

            return "Moderate Match"

        elif percentage >= 40:

            return "Weak Match"

        else:

            return "Poor Match"

    # ============================================================
    # Recruiter Decision
    # ============================================================

    @classmethod
    def is_good_match(
        cls,
        similarity: float,
    ) -> bool:
        """
        Determines whether the candidate is
        a good semantic match.

        Returns True if similarity >= 70%.
        """

        return similarity >= 0.70

    # ============================================================
    # Complete Matching Report
    # ============================================================

    @classmethod
    def generate_report(
        cls,
        resume_embedding,
        job_embedding,
    ) -> dict:
        """
        Generates a complete semantic matching report.
        """

        similarity = cls.calculate_similarity(
            resume_embedding,
            job_embedding,
        )

        percentage = round(
            similarity * 100,
            2,
        )

        return {

            "similarity": similarity,

            "similarity_percentage": percentage,

            "match_level": cls.match_level(
                similarity
            ),

            "is_good_match": cls.is_good_match(
                similarity
            ),

        }        