from pydantic import BaseModel

class SignupSchema(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str
