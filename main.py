from fastapi import FastAPI
from database.db import Base, engine, SessionLocal
from models.pydantic import SignupSchema
from routes.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)
