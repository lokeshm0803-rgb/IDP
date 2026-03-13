import easyocr
from app.parsers.base_parser import BaseParser

from app.logging.logger import logger

class EasyOCRParser(BaseParser):

    def __init__(self):
        self.reader = easyocr.Reader(['en'])

    def extract(self, file_path: str):

        results = self.reader.readtext(file_path)

        text = " ".join([r[1] for r in results])
        logger.info("Text extracted from image using EasyOCRParser")
        return text