import fitz  # PyMuPDF


class PDFParser:
    """
    Utility class for extracting text from PDF files.
    """

    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extract all text from a PDF file.

        Args:
            file_path (str): Path to the PDF.

        Returns:
            str: Extracted text.
        """

        try:
            document = fitz.open(file_path)

            text = ""

            for page in document:
                text += page.get_text()

            document.close()

            return text.strip()

        except Exception as e:
            raise Exception(f"Error extracting PDF text: {e}")