from fastapi import FastAPI
from app.database.database import engine, Base
from app.api.routes import router

app = FastAPI(
    title="Invoice Processing API",
    description="API for uploading and extracting invoice data"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)