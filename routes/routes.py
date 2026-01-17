from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.deps import get_db
from models.pydantic import SignupSchema, LoginRequest
from services.data import signup_user
from database.db import SessionLocal

router = APIRouter()

@router.post("/signup")
def signup(user: SignupSchema, db: Session = Depends(get_db)):
    return signup_user(db, user.name, user.email, user.password)
