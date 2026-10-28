# from fastapi import HTTPException, status
# from sqlalchemy.orm import Session
# from building.auth.user.client.dao import UserMemberDAO
# from building.auth.user.client.model import UserMemberModel, UserMemberResponse, LoginResponse, TokenResponse
# from building.client.member.dao import MemberDAO
# from building.database.schemas.member_user_schema import UserMemberSchema
# from utils.auth_service import AuthService
#
#
# class UserMemberService:
#     def __init__(self, database: Session):
#         self.dao = UserMemberDAO(database)
#         self.dao_member = MemberDAO(database)
#         self.auth_helper = AuthService(database=database, dao_class=UserMemberDAO)
#
#     # Metodo vai passar para parte administrativa
#     # Metodo vai passar para parte administrativa
#
#     def create(self, user_data: UserMemberModel) -> UserMemberResponse:
#         checked_user = self.dao.find_by_username(user_data.username)
#         if checked_user:
#             if checked_user.status:
#                 raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User Already Exist!')
#         client = self.dao_member.find_by_id(user_data.member_id)
#         if not client:
#             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Parent Data(Employee) Not Found!')
#         if client:
#             if not client.status:
#                 raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Employee Is Disable')
#
#         new = UserMemberSchema(
#             description=user_data.description,
#             status=user_data.status,
#             member_id=user_data.member_id,
#             password=self.auth_helper.hash_password(user_data.password),
#             username=user_data.username,
#             profile_pic_url='/media/member/user/profileImages/6050714.png'
#         )
#         return self.dao.create(new)
#
# # from utils.database import SessionLocal
# # from building.database import models
# # database = SessionLocal()
# # try:
# #     service = UserMemberService(database)
# #     to = service.verify_token('eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidHlwZSI6ImFjY2VzcyIsImV4cCI6MTc5MDAwNzA5MSwiaWF0IjoxNzkwMDA1MjkxfQ.p3FiAHJ7JGR_ts85PFtwN42GITDUU__mTm7zf3NOZvU')
# #     print('Result: ', to.username)
# #     data = UserMemberModel(
# #         username="Client",
# #         password="Informatico@12",
# #         description="Test User",
# #         member_id=1,
# #         status=True
# #     )
# #     # user = service.create(data)
# #     user = service.get_user_login('Client', 'Informatico@12')
# #     print(user)
# #     data_set = service.populate_dashboard(1)
# #     print(type(data_set))
# #     print(data_set)
# # for dados in data_set:
# #     print(dados[0])
# # if data_set:
# #     user, member, client, apartment, building, contact, address = data_set
# # for user, member, client, apartment, building, contact, address in data_set:
# #     print(type(user))
# #     print(user.username)
# #     print(member.name)
# #     print(client.surname)
# #     print(apartment.floor)
# #     print(building.name)
# #     print(contact.phone)
# #     print(address.province)
# # else:
# #     print("Utilizador não encontrado.")
# # print(user.username)
# # print(user.description)
# # print(user.member_id)
# # print(user.status)
# # print(user.created_at)
# # print(user.updated_at)
# # print(user.token)
# # finally:
# #     database.close()
