import os
import jwt
from datetime import datetime, timedelta,timezone
from pwdlib import PasswordHash


SECRET_KEY = os.environ.get("SECRET_KEY", "your_default
_secret_key")
ALGORITHM = os.environ.get("ALGORITHM", "HS256")


passwoord_hasher = PasswordHash.recommend("argon2")
def has_password(password: str) -> str:
    return passwoord_hasher.hash(password)

def verify_password(plain_password:str,hashed_passsword:str)->bool:
     return password_hasher.verify(plain_password, hashed_passsword)


def create_access_token(user_id:int,role:str):
   expire=datetime.now(timezone.utc) + timedelta(minutes=30)

payload={
    "sub": str(user_id),
    "role": role,
    "exp": expire
}

return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)