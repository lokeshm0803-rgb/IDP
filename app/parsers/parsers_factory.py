from app.parsers.image_parsers.easy_ocr import EasyOCRParser
from app.parsers.image_parsers.paddle_ocr import PaddleOCRParser
from app.parsers.image_parsers.tesseract_ocr import TesseractOCRParser
from app.parsers.pdf_parsers.pdfplumber_parser import PDFPlumberParser
from app.parsers.pdf_parsers.pypdf_parser import PyPDFParser
from app.parsers.docx_parsers.docx_parser import DocxParser
from app.parsers.txt_parsers.txt_parser import TxtParser
from app.logging.logger import logger

class ParserFactory:

    @staticmethod    
    def get_parser(content_type: str):
        if content_type == "application/pdf":
            logger.info("PDF parsers selected")
            return [
                PyPDFParser(),
                PDFPlumberParser(),
                PaddleOCRParser()
            ]
        elif content_type.startswith("image/"):
            logger.info("OCR parsers selected")

            return [
                PaddleOCRParser(),
                TesseractOCRParser(),
                EasyOCRParser()
            ]
        elif content_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            logger.info("DocxParser selected")
            return DocxParser()
        elif content_type == "text/plain":
            logger.info("TxtParser selected")
            return TxtParser()
        else:
            logger.error(f"Unsupported content type: {content_type}")
            raise ValueError(f"Unsupported content type: {content_type}")