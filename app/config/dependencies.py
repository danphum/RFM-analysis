from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from config.database import get_db
from repositories.user_repositories import UserRepository
from services.auth_services import AuthServices

DbSession = Annotated[Session, Depends(get_db)]


def get_user_repo(db: DbSession) -> UserRepository:
    return UserRepository(db)


UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repo)]

def get_auth_service(repo: UserRepositoryDep) -> AuthServices:
    return AuthServices(repo)


AuthServicesDep = Annotated[AuthServices, Depends(get_auth_service)]