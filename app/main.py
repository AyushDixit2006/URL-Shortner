from fastapi import FastAPI

from app.api.routes import router
from app.database.base import Base
from app.database.connection import engine


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="LOBB URL Shortener",
    description="A URL shortening API built with FastAPI and PostgreSQL",
    version="1.0.0"
)


app.include_router(router)