import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models #noqa: F401(makes the tables known to SQLAlchemy)
from app.database import Base, engine
from app.routers import auth, books, loans

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="LibraryDesk", version="1.0.0")

app.include_router(auth.router)
app.include_router(books.router)
app.include_router(loans.router)

@app.get("/health")
def health():
    return{"status":"ok"}
