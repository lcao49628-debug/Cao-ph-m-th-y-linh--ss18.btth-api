from fastapi import FastAPI

from database import Base, engine
from models import *
from routers.router import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Course API")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "api đang chạy"}