from sqlalchemy.orm import Session
from models.table import User
from passlib.hash import argon2
from auth.auth import create_access_token

def signup_user(db: Session, name: str, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if user:
        return {"message": "Email already exists"}

    hashed_password = argon2.hash(password)

    new_user = User(name=name,email=email,password=hashed_password)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Signup successful"}


def login(db, email:str, password:str):
    user = db.query(Student).filter(and_(Student.email == email)).first()
    if user and argon2.verify(password, user.password):
        token = create_access_token(data={"sub":user.email, "user_id":user.id})
        return {"message":"Login successful", "token":token}
    return{"message": "Invalid email or password"}

def logout_user():
    return {"message": "Logged out successfully"}
