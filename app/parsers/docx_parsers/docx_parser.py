from docx import Document
from app.parsers.base_parser import BaseParser
from app.logging.logger import logger


class DocxParser(BaseParser):

    def extract(self, file_path: str) -> str:

        doc = Document(file_path)
        text = "\n".join([p.text for p in doc.paragraphs])
        logger.info("Finished extracting text from DOCX Parser")
        return text