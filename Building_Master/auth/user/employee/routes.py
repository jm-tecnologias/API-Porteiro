from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.auth.user.employee.model import LoginTokenResponse, UserCreate
from Building_Master.auth.user.employee.service import UserService
from building.database.database import get_database

user_router = APIRouter(prefix='/building/auth/user/employee', tags=['Authentication', 'Login'])


def get_service(database: Session = Depends(get_database)) -> UserService:
    return UserService(database)


@user_router.post('/login', response_model=LoginTokenResponse, status_code=status.HTTP_200_OK)
async def login(model: UserCreate, service: UserService = Depends(get_service)) -> LoginTokenResponse:
    return service.get_user_login(model.username, model.password)
