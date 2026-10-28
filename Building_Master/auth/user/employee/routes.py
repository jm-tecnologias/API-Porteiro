from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from building.database import models
from Building_Master.auth.user.employee.model import LoginTokenResponse, UserCreate
from Building_Master.auth.user.employee.service import UserService
from Building_Master.database.master_database import get_master_database

teste_user_router = APIRouter(prefix='/auth/user', tags=['Authentication', 'Login'])


def get_service(database: Session = Depends(get_master_database)) -> UserService:
    return UserService(database)


@teste_user_router.post('/login', response_model=LoginTokenResponse, status_code=status.HTTP_200_OK)
async def login(model: UserCreate, service: UserService = Depends(get_service)) -> LoginTokenResponse:
    return service.get_user_login(model.username, model.password)
