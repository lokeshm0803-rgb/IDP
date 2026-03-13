from paddleocr import PaddleOCR
from app.parsers.base_parser import BaseParser
from app.logging.logger import logger

class PaddleOCRParser(BaseParser): 

    def __init__(self):
        self.ocr = PaddleOCR(use_angle_cls=True, lang='en', enable_mkldnn=False)

    def extract(self,file_path: str) -> str:

        try:
            result = self.ocr.ocr(file_path)
            texts = result[0]["rec_texts"]
            full_text = " ".join(texts)
            logger.info("Text extracted from image using PaddleOCR")
            return full_text
        except Exception as e:
            logger.error(f"Error occurred while extracting text from image: {e}")
            raise Exception(f"Error occurred while extracting text from image: {e}")