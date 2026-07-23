import re
from typing import List


class TextCleaner:
    """
    Utility class for cleaning and preprocessing resume text.
    """

    @staticmethod
    def clean(text: str) -> str:
        """
        Clean extracted resume text.
        """

        if not text:
            return ""

        # Convert to lowercase
        text = text.lower()

        # Remove URLs
        text = re.sub(r"http\S+|www\S+", " ", text)

        # Remove email addresses
        text = re.sub(r"\S+@\S+", " ", text)

        # Replace line breaks and tabs with spaces
        text = text.replace("\n", " ")
        text = text.replace("\r", " ")
        text = text.replace("\t", " ")

        # Keep letters, numbers and common programming symbols
        text = re.sub(r"[^a-z0-9+#./\- ]", " ", text)

        # Remove multiple spaces
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    @staticmethod
    def tokenize(text: str) -> List[str]:
        """
        Split cleaned text into tokens.
        """
        return text.split()