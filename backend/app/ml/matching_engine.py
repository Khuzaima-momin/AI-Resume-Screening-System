from sklearn.metrics.pairwise import cosine_similarity


class ResumeMatcher:
    """
    Calculates semantic similarity between
    a resume embedding and a job embedding.
    """

    @staticmethod
    def calculate_similarity(resume_embedding, job_embedding) -> float:
        """
        Returns cosine similarity between 0 and 1.
        """

        try:
            similarity = cosine_similarity(
                [resume_embedding],
                [job_embedding]
            )[0][0]

            return round(float(similarity), 4)

        except Exception:
            return 0.0