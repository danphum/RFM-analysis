import os
from datetime import UTC, datetime, timedelta

import bcrypt
import jwt
from fastapi import HTTPException, status
from dotenv import load_dotenv

from dtos.user import UserResponse
from models.user import User
from repositories.user_repositories import UserRepository

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY environment variable is not set!")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 90

class AuthServices():
    def __init__(self, repo: UserRepository):
        self.repo = repo

    @staticmethod
    def hash_password(password:str)->str:
        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        return hashed.decode("utf-8")
    
    def register(self,user)->UserResponse:
        if self.repo.check_user(user.username):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already used.")

        hashed_password =self.hash_password(user.password)
        new_user = User(
            **user.model_dump(exclude={"password"}), hashed_password=hashed_password
        )
        self.repo.add_user(new_user)
        return new_user

    @staticmethod
    def verify_password(plain_password:str,hashed_password:str)->bool:
        user_byte = plain_password.encode("utf-8")
        hash_byte = hashed_password.encode("utf-8")
        return bcrypt.checkpw(user_byte, hash_byte)

    @staticmethod
    def create_access_token(data: dict, expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES):
        to_encode = data.copy()
        expire = datetime.now(UTC) + timedelta(minutes=expires_minutes)
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    def login(self,user):
        user_in_db = self.repo.check_user(user.username)
        if not user_in_db or not self.verify_password(
           user.password, user_in_db.hashed_password
        ):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect Username or Password", headers={"WWW-Authenticate": "Bearer"})
        token_payload = {"sub": user_in_db.username}
        token = self.create_access_token(token_payload)
        return{
            "access_token": token,
            "token_type": "bearer",
        }

    @staticmethod
    def check_jwt(token: str) -> dict:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return payload
        except jwt.ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired"
            )
        except jwt.InvalidTokenError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            )