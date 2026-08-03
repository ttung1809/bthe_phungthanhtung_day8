from fastapi import FastAPI

from database import Base
from database import engine

from routers.books import router as book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management API"
)

app.include_router(book_router)