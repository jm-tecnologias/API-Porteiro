from Building_Master.user.dao import UserDAO
from Building_Master.user.model import UserCreate, UserResponse, LoginTokenResponse
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.database.schema.user_schema import UserSchema
from utils.auth_service import AuthService


class UserService:
    def __init__(self, database: Session):
        self.dao = UserDAO(database)
        self.auth_helper = AuthService(database=database, dao_class=UserDAO)

    def create(self, user_data: UserCreate) -> UserResponse:
        checked_user = self.dao.find_by_username(user_data.username)
        if checked_user:
            if checked_user.is_active:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User Already Exist!')

        new = UserSchema(
            username=user_data.username,
            password=self.auth_helper.hash_password(user_data.password),
            name=user_data.name,
            surname=user_data.surname,
            flag=user_data.flag,
            role=user_data.role,
            member_id=user_data.member_id,
            building_id=user_data.building_id,
            description=user_data.description
        )
        return self.dao.create(new)

    def get_user_login(self, username: str, password: str) -> LoginTokenResponse:
        user = self.dao.find_by_username(username)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        elif not self.auth_helper.verify_password(password, user.password):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Password is incorrect")

        access_token = self.auth_helper.create_token(user.id)

        return LoginTokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=user,
        )

    def find_by_id(self, user_id: int) -> UserResponse:
        user = self.dao.find_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='User Not Found!')
        return user


# from Building_Master.database.master_database import MasterSessionLocal
# from Building_Master.database import models
# database = MasterSessionLocal()
# try:
#     service = UserService(database)
#     data = UserCreate(
#         username='ClientMBT',
#         password="Informatico@12",
#         name='Client',
#         surname='Test2',
#         flag='Client',
#         building_id=4,
#         description="Cliente de teste MBT",
#     )
#     user = service.create(data)
# #     print(service.get_user_login('gatekeeper', 'Informatico@12'))
# finally:
#     database.close()
