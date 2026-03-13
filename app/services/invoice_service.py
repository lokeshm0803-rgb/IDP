from app.llm.extractor import extract_information
from app.logging.logger import logger
from app.parsers.parsers_factory import ParserFactory


def process_invoice(file_path: str, content_type: str):

    parsers = ParserFactory.get_parser(content_type)
    document_text = ""
    for parser in parsers:
        try:
            document_text = parser.extract(file_path)
            if document_text.strip():
                logger.info(f"Extraction successful with {parser.__class__.__name__}")
                break

        except Exception as e:
            logger.error(f"{parser.__class__.__name__} failed: {str(e)}")

    if not document_text.strip():
        logger.warning(f"No text extracted from the document: {file_path}")
        return {"error": "No text could be extracted"}

    extracted_data = extract_information(document_text)

    if not extracted_data:
        logger.error("LLM extraction failed")
        raise Exception("LLM extraction failed")

    logger.info("Invoice extraction completed successfully")

    return extracted_data