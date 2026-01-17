from jose import jwt 
from datetime import timedelta,datetime
from fastapi import Depends

SECRET_KEY = "fastAPI"
EXPIRE_KEY = 30
ALGORITHM = "HS256"
def create_access_token(data:dict):
    encode_text = data.copy()
    expire=(datetime.now()+timedelta(minutes=EXPIRE_KEY))
    encode_text.update({"exp":expire})
    token=jwt.encode(encode_text, SECRET_KEY, algorithm = ALGORITHM)
    return token
