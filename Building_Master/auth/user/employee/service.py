from Building_Master.auth.user.employee.dao import UserDAO
from Building_Master.auth.user.employee.model import UserCreate, UserResponse, LoginTokenResponse
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.database.schema.user_schema import UserSchema
from Building_Master.rh.employee.dao import EmployeeDAO
from utils.auth_service import AuthService


class UserService:
    def __init__(self, database: Session):
        self.dao = UserDAO(database)
        self.dao_employee = EmployeeDAO(database)
        self.auth_helper = AuthService(database=database, dao_class=UserDAO)

    def create(self, user_data: UserCreate) -> UserResponse:
        checked_user = self.dao.find_by_username(user_data.username)
        if checked_user:
            if checked_user.status:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User Already Exist!')
        employee = self.dao_employee.find_by_id(user_data.employee_id)
        if not employee:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Parent Data(Employee) Not Found!')
        if employee:
            if not employee.is_active:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Employee Is Disable')

        new = UserSchema(
            description=user_data.description,
            employee_id=user_data.employee_id,
            password=self.auth_helper.hash_password(user_data.password),
            username=user_data.username
        )
        return self.dao.create(new)

    def get_user_login(self, username: str, password: str) -> LoginTokenResponse:
        user = self.dao.find_by_username(username)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        elif not self.auth_helper.verify_password(password, user.password):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Password is incorrect")

        employee = self.dao_employee.find_by_id(user.employee_id)
        if not employee:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Parent Data(Employee) Not Found!')
        if employee:
            if not employee.is_active:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Employee Is Disable')
        access_token = self.auth_helper.create_token(user.id)

        return LoginTokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=user,
            employee=employee
        )
            #
            # user=UserResponse(
            #     id=user.id,
            #     username=user.username,
            #     description=user.description,
            #     employee_id=user.employee_id,
            #     is_active=user.is_active,
            #     created_at=user.created_at,
            #     updated_at=user.updated_at
            # ),
            # employee=EmployeeResponse(
            #     id=employee.id,
            #     code=employee.code,
            #     name=employee.name,
            #     surname=employee.surname,
            #     description=employee.description,
            #     building_id=employee.building_id,
            #     is_active=employee.is_active,
            #     created_at=employee.created_at,
            #     updated_at=employee.updated_at
            # )
        # )




# from Building_Master.database.master_database import MasterSessionLocal
# from Building_Master.database import models
# from building.database import models
# database = MasterSessionLocal()
# try:
#     service = UserService(database)
#     data = UserCreate(
#         username="gatekeeper",
#         password="Informatico@12",
#         description="Responsavel pelas gestao do edificio, pesssoal, registos de cliente e membros assim como gestao de relatorios",
#         employee_id=1
#     )
#     user = service.create(data)
# #     print(service.get_user_login('gatekeeper', 'Informatico@12'))
# finally:
#     database.close()
