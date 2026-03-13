from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from app.database.database import Base

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String, nullable=False)
    content_type = Column(String, nullable=False)
    extracted_data = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

