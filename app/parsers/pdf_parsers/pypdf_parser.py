from pypdf import PdfReader
from app.parsers.base_parser import BaseParser
from app.logging.logger import logger
from app.parsers.image_parsers.paddle_ocr import PaddleOCRParser

from pdf2image import convert_from_path
import tempfile
import os


class PyPDFParser(BaseParser):


    @staticmethod
    def extract(file_path: str) -> str:
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            if text.strip():
                logger.info("Text extracted from pdf using PyPDFParser")
                return text
            
            logger.info("No text found in PDF. Using PaddleOCR fallback...")

            
            ocr_parser = PaddleOCRParser()

            images = convert_from_path(file_path)

            for image in images:

                with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_img:
                    image.save(temp_img.name)
                    text += ocr_parser.extract(temp_img.name) + "\n"
                    os.remove(temp_img.name)
                
            return text
        
        except Exception as e:
            logger.error(f"Error occurred while extracting text from PDF: {e}")
            raise Exception(f"Error occurred while extracting text from PDF: {e}")
        