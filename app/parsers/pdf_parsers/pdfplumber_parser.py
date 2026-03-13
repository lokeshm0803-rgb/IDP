import pdfplumber
from app.parsers.base_parser import BaseParser
from app.logging.logger import logger


class PDFPlumberParser(BaseParser):

    def extract(self, file_path: str) -> str:
        try:
            text = ""

            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""

            logger.info("Text extracted from pdf using PDFPlumberParser")
            return text

        except Exception as e:
            logger.error(f"PDFPlumberParser failed: {str(e)}")
            return ""