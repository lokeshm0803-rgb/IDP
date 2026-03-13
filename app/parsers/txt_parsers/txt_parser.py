from app.parsers.base_parser import BaseParser
from app.logging.logger import logger


class TxtParser(BaseParser):

    def extract(self, file_path: str) -> str:

        logger.info(f"Reading TXT file: {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            logger.info("Text reading completed from txt file")
            return f.read()