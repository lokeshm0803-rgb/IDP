from pydantic import BaseModel, Field
from typing import Dict, Any
from datetime import datetime


class InvoiceResponse(BaseModel):

    id: int
    file_name: str
    content_type: str
    extracted_data: Dict[str, Any]
    created_at: datetime

    class Config:
        from_attributes = True