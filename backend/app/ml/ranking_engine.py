class RankingEngine:
    """
    Calculates ATS score and ranks candidates.
    """

    @staticmethod
    def calculate_score(
        similarity: float,
        matched: int,
        required: int,
    ) -> float:

        # -------------------------
        # Skill Match Percentage
        # -------------------------

        if required == 0:
            skill_score = 100
        else:
            skill_score = (matched / required) * 100

        # -------------------------
        # Semantic Similarity
        # -------------------------

        similarity_score = similarity * 100

        # -------------------------
        # Final Weighted Score
        # -------------------------

        final_score = (
            similarity_score * 0.70
            +
            skill_score * 0.30
        )

        return round(final_score, 2)

    @staticmethod
    def rank(candidates):

        candidates.sort(
            key=lambda x: x["ats_score"],
            reverse=True,
        )

        for index, candidate in enumerate(candidates):

            candidate["rank"] = index + 1

        return candidates