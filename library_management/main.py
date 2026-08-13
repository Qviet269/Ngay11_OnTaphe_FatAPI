from fastapi import FastAPI
from database import engine, Base
from routers import book_router

app = FastAPI(title="Library Management - Day 11 Hackathon")

Base.metadata.create_all(bind=engine)

app.include_router(book_router.router)
