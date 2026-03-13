import pytesseract
import cv2
from PIL import Image
from app.parsers.base_parser import BaseParser
from app.logging.logger import logger

class TesseractOCRParser(BaseParser):

    def extract(self, file_path: str) -> str:

        image = cv2.imread(file_path)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        text = pytesseract.image_to_string(gray)
        logger.info("Text extracted from image using TesseractOCRParser")
        return text