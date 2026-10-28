# from fastapi import APIRouter, Depends, status
# from sqlalchemy.orm import Session
# from building.auth.user.client.model import UserMemberModel, UserMemberResponse
# from building.auth.user.client.service import UserMemberService
# from Building_Master.database.tenant_database import get_slave_database
#
# admin_client_user_router = APIRouter(prefix='/building/auth/user/client', tags=['Authentication', 'login'])
#
#
# def get_service(database: Session = Depends(get_slave_database)) -> UserMemberService:
#     return UserMemberService(database)
#
#
# @admin_client_user_router.post('/register', response_model=UserMemberResponse, status_code=status.HTTP_200_OK)
# async def login(model: UserMemberModel, service: UserMemberService = Depends(get_service)) -> UserMemberResponse:
#     return service.create(model)
