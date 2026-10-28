# from fastapi import APIRouter, Depends, status
# from sqlalchemy.orm import Session
#
# from building.auth.user.employee.model import UserEmployeeModel, ModelLogin, UserEmployee, LoginTokenResponse
# from building.auth.user.employee.service import UserEmployeeService
# from Building_Master.database.tenant_database import get_slave_database
#
# employee_user_router = APIRouter(prefix='/building/auth/user/employee', tags=['Authentication', 'Login'])
#
#
# def get_service(database: Session = Depends(get_slave_database)) -> UserEmployeeService:
#     return UserEmployeeService(database)
#
#
# @employee_user_router.post('/login', response_model=LoginTokenResponse, status_code=status.HTTP_200_OK)
# async def login(model: UserEmployeeModel, service: UserEmployeeService = Depends(get_service)) -> LoginTokenResponse:
#     return service.get_user_login(model.username, model.password)
