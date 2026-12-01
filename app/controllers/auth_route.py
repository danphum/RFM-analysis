from typing import Annotated

from fastapi import APIRouter,Depends,status
from fastapi.security import OAuth2PasswordRequestForm

from config.dependencies import AuthServicesDep
from dtos.user import UserResponse,UserCreate,UserAuth

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

@router.post(
    "/register",status_code=status.HTTP_201_CREATED,response_model=UserResponse
)
def register(user_in:UserCreate,service: AuthServicesDep):
    return service.register(user_in)

@router.post("/login")
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: AuthServicesDep,
):
    user_in = UserAuth(username=form_data.username, password=form_data.password)
    return service.login(user_in)