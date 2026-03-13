import logging
import os


class Logger:

    LOG_DIR = "logs"
    LOG_FILE = os.path.join(LOG_DIR, "app.log")

    @classmethod
    def get_logger(cls, logger_name: str):

        os.makedirs(cls.LOG_DIR, exist_ok=True)

        logger = logging.getLogger(logger_name)
        logger.setLevel(logging.INFO)

        if not logger.handlers:

            file_handler = logging.FileHandler(cls.LOG_FILE)

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(name)s | %(filename)s | %(message)s"
            )

            file_handler.setFormatter(formatter)

            logger.addHandler(file_handler)

        return logger
    

logger = Logger.get_logger("idp_logger")
