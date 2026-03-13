from fastapi import APIRouter, File, HTTPException, UploadFile, Depends,status
from sqlalchemy.orm import Session
import os
import shutil
import uuid

from app.services.invoice_service import process_invoice
from app.logging.logger import logger
from app.database.database import Database
from app.models.invoice_model import Invoice
from app.schemas.invoice_schema import InvoiceResponse

router = APIRouter(tags=["Invoice APIs"])

upload_dir = "uploads/"


@router.get("/invoices", status_code=status.HTTP_200_OK)
def get_invoices(db: Session = Depends(Database.get_db)):
    try:
        invoices = db.query(Invoice).all()
        if not invoices:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No invoices found"
            )
        return invoices

    except Exception as e:
        logger.error(f"Error fetching invoices: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error"
        )

@router.get("/invoice/{invoice_id}", status_code=status.HTTP_200_OK)
def get_invoice(invoice_id: int, db: Session = Depends(Database.get_db)):

    try:
        invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
        if not invoice:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Invoice not found"
            )
        return invoice
    except Exception as e:
        logger.error(f"Error fetching invoice {invoice_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error"
        )

@router.post("/upload", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
def upload_file(file: UploadFile = File(...), db: Session =Depends(Database.get_db)):

    logger.info(f"Received file upload request: {file.filename}")

    allowed_extensions = ["application/pdf", "image/png", "image/jpeg", "image/jpg"]

    if file.content_type not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported file type. Only PDF, PNG, JPG allowed."
        )

    os.makedirs(upload_dir, exist_ok=True)

    unique_filename = f"{uuid.uuid4()}_{file.filename}"

    file_path = os.path.join(upload_dir, unique_filename)

    with open(file_path, "wb") as buffered_file:
        shutil.copyfileobj(file.file, buffered_file)

    extracted_info = process_invoice(file_path, file.content_type)

    if not extracted_info.get("is_invoice"):
        raise HTTPException(
            status_code=422,
            detail="Uploaded document is not an invoice"
        )

    invoice_record = Invoice(
        file_name=unique_filename,
        content_type=file.content_type,
        extracted_data=extracted_info
    )

    db.add(invoice_record)
    db.commit()
    db.refresh(invoice_record)

    return invoice_record