import re
from typing import Dict

import fitz  # PyMuPDF


class PDFParser:
    """
    Professional PDF Parser for ATS Systems.

    Features
    --------
    ✓ Multi-page extraction
    ✓ Cleans noisy formatting
    ✓ Removes duplicate blank lines
    ✓ Removes page numbers
    ✓ Handles encrypted PDFs
    ✓ Preserves reading order
    ✓ Returns metadata
    ✓ ATS-friendly output
    """

    # =====================================================
    # Clean Text
    # =====================================================

    @staticmethod
    def clean_text(text: str) -> str:

        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r", "\n")

        # Replace tabs
        text = text.replace("\t", " ")

        # Remove multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Remove multiple blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        # Remove page numbers like:
        # Page 1
        # Page 2 of 10

        text = re.sub(
            r"Page\s+\d+(\s+of\s+\d+)?",
            "",
            text,
            flags=re.IGNORECASE,
        )

        # Remove extra spaces before newline
        text = re.sub(
            r" +\n",
            "\n",
            text,
        )

        return text.strip()

    # =====================================================
    # Extract Metadata
    # =====================================================

    @staticmethod
    def extract_metadata(document) -> Dict:

        metadata = document.metadata or {}

        return {

            "title":
                metadata.get("title"),

            "author":
                metadata.get("author"),

            "creator":
                metadata.get("creator"),

            "producer":
                metadata.get("producer"),

            "pages":
                document.page_count,

        }

    # =====================================================
    # =====================================================
    # Extract Text
    # =====================================================

    @classmethod
    def extract_text(
        cls,
        file_path: str,
    ) -> str:
        """
        Extract clean ATS-friendly text from a PDF.

        Args:
            file_path: Path to PDF

        Returns:
            Clean extracted text
        """

        try:

            document = fitz.open(file_path)

            # Handle encrypted PDFs
            if document.needs_pass:

                try:
                    document.authenticate("")
                except Exception:
                    raise Exception(
                        "Password protected PDF."
                    )

            pages = []

            for page in document:

                page_text = page.get_text(
                    "text",
                    sort=True,
                )

                if page_text:

                    page_text = cls.clean_text(
                        page_text
                    )

                    pages.append(page_text)

            document.close()

            full_text = "\n\n".join(pages)

            full_text = cls.clean_text(full_text)

            return full_text

        except Exception as e:

            raise Exception(
                f"Error extracting PDF text: {str(e)}"
            )

    # =====================================================
    # Extract Full Document
    # =====================================================

    @classmethod
    def parse(
        cls,
        file_path: str,
    ) -> Dict:
        """
        Returns both metadata and extracted text.
        """

        try:

            document = fitz.open(file_path)

            if document.needs_pass:

                try:
                    document.authenticate("")
                except Exception:
                    raise Exception(
                        "Password protected PDF."
                    )

            metadata = cls.extract_metadata(
                document
            )

            pages = []

            for page in document:

                text = page.get_text(
                    "text",
                    sort=True,
                )

                if text:

                    pages.append(
                        cls.clean_text(text)
                    )

            document.close()

            return {

                "text": cls.clean_text(
                    "\n\n".join(pages)
                ),

                "metadata": metadata,

            }

        except Exception as e:

            raise Exception(
                f"Unable to parse PDF: {str(e)}"
            )

    # =====================================================
    # =====================================================
    # Remove Header / Footer Noise
    # =====================================================

    @staticmethod
    def remove_headers_footers(text: str) -> str:

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        if len(lines) < 6:
            return text

        # Remove repeated first line
        if lines.count(lines[0]) > 1:
            lines = [
                line for line in lines
                if line != lines[0]
            ]

        # Remove repeated last line
        if len(lines) > 2:

            last = lines[-1]

            if lines.count(last) > 1:

                lines = [
                    line for line in lines
                    if line != last
                ]

        return "\n".join(lines)

    # =====================================================
    # Remove Duplicate Lines
    # =====================================================

    @staticmethod
    def remove_duplicate_lines(text: str) -> str:

        seen = set()

        cleaned = []

        for line in text.split("\n"):

            line = line.strip()

            if not line:
                continue

            key = line.lower()

            if key not in seen:

                seen.add(key)

                cleaned.append(line)

        return "\n".join(cleaned)

    # =====================================================
    # ATS Optimization
    # =====================================================

    @classmethod
    def optimize_for_ats(
        cls,
        text: str,
    ) -> str:

        text = cls.clean_text(text)

        text = cls.remove_headers_footers(text)

        text = cls.remove_duplicate_lines(text)

        # Normalize bullets
        text = text.replace("•", "-")
        text = text.replace("▪", "-")
        text = text.replace("●", "-")
        text = text.replace("◦", "-")

        # Normalize dashes
        text = text.replace("–", "-")
        text = text.replace("—", "-")

        # Normalize quotes
        text = text.replace("“", '"')
        text = text.replace("”", '"')
        text = text.replace("’", "'")

        return text.strip()

    # =====================================================
    # Statistics
    # =====================================================

    @staticmethod
    def get_statistics(text: str):

        words = text.split()

        return {

            "characters": len(text),

            "words": len(words),

            "lines": len(text.split("\n")),

            "estimated_reading_time":
                round(len(words) / 200, 2),

        }

    # =====================================================
    # =====================================================
    # Professional Parse Method
    # =====================================================

    @classmethod
    def parse(
        cls,
        file_path: str,
    ) -> Dict:

        try:

            document = fitz.open(file_path)

            if document.needs_pass:

                if not document.authenticate(""):

                    raise Exception(
                        "Password protected PDF."
                    )

            metadata = cls.extract_metadata(
                document
            )

            pages = []

            for page in document:

                page_text = page.get_text(
                    "text",
                    sort=True,
                )

                if page_text:

                    page_text = cls.optimize_for_ats(
                        page_text
                    )

                    pages.append(page_text)

            document.close()

            final_text = "\n\n".join(
                pages
            )

            final_text = cls.optimize_for_ats(
                final_text
            )

            statistics = cls.get_statistics(
                final_text
            )

            return {

                "text": final_text,

                "metadata": metadata,

                "statistics": statistics,

            }

        except Exception as e:

            raise Exception(
                f"Unable to parse PDF: {str(e)}"
            )

    # =====================================================
    # Backward Compatibility
    # =====================================================

    @classmethod
    def extract_text(
        cls,
        file_path: str,
    ) -> str:
        """
        Keeps compatibility with the rest of the project.
        Existing code using:

        PDFParser.extract_text(...)

        will continue working.
        """

        result = cls.parse(file_path)

        return result["text"]