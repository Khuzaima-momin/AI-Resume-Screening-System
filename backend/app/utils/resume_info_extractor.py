import re


class ResumeInfoExtractor:

    @staticmethod
    def extract(text: str):

        if not text:
            return {
                "candidate_name": "Unknown Candidate",
                "email": None,
                "phone": None,
            }

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        candidate_name = "Unknown Candidate"

        # Usually the first non-empty line is the name
        if lines:

            first_line = lines[0]

            if len(first_line.split()) <= 4:
                candidate_name = first_line.title()

        email_match = re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text,
        )

        phone_match = re.search(
            r"(\+?\d[\d\s\-]{8,15}\d)",
            text,
        )

        return {

            "candidate_name": candidate_name,

            "email": email_match.group(0)
            if email_match
            else None,

            "phone": phone_match.group(0)
            if phone_match
            else None,
        }