from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from client.member.dao import MemberDAO
from client.member.model import MemberResponse, MemberModel
from client.database.schemas import MemberSchema
from utils.apiConfig import API_CONFIG
from utils.qrcode_service import QRCodeService


class MemberService:
    def __init__(self, database: Session):
        self.dao = MemberDAO(database)

    def create(self, model: MemberModel) -> MemberResponse:
        member = self.dao.find_by_name(model.name)
        if member:
            if member.surname == model.surname and member.status is True:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Member Already Exist!')
        new = MemberSchema(
            user_id=model.user_id,
            client_id=model.client_id,
            apartment_id=model.apartment_id,
            doc_id=model.doc_id,
            name=model.name,
            surname=model.surname,
            phone=model.phone,
            email=model.email,
            client_relationship=model.client_relationship,
            description=model.description,
            profile_pic_url='/media/member/user/profileImages/6050714.png'
        )
        try:
            new_member = self.dao.create(new)
            if new_member:
                QRCodeService.generate_qrcode('M', new_member.token)
            return new_member

        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Was Not Possible TO Add Data!')

    def update(self, member_id: int, member_data: MemberModel) -> MemberResponse:
        member = self.dao.find_by_id(member_id)
        if not member:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Member Not Found!')
        data = member_data.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(member, field, value)
        try:
            return self.dao.update(member)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                                detail='Was Not Possible To Update Data!')

    def list_all(self) -> list[MemberResponse]:
        return self.dao.find_all()

    def get_members(self, client_id: int) -> list[MemberResponse]:
        return self.dao.get_members_by_client_id(client_id)

    def find_member_by_id(self, member_id: int) -> MemberResponse:
        me = self.dao.find_by_id(member_id)
        # return me
        return MemberResponse(
            user_id=me.user_id,
            client_id=me.client_id,
            apartment_id=me.apartment_id,
            doc_id=me.doc_id,
            name=me.name,
            surname=me.surname,
            phone=me.phone,
            email=me.email,
            client_relationship=me.client_relationship,
            description=me.description,
            status=me.status,
            profile_pic_url=API_CONFIG['BASE_URL'] + me.profile_pic_url,
            qrcode_url=(API_CONFIG['BASE_URL'] + f"/media/qrcodes/M{me.token}.png"),
            id=me.id,
            token=me.token,
            created_at=me.created_at,
            updated_at=me.updated_at,
            visitors=me.visitors,
        )

    def scan_member(self, token: str) -> MemberResponse:
        me = self.dao.find_by_token(token[1:])
        return MemberResponse(
            user_id=me.user_id,
            client_id=me.client_id,
            apartment_id=me.apartment_id,
            doc_id=me.doc_id,
            name=me.name,
            surname=me.surname,
            phone=me.phone,
            email=me.email,
            client_relationship=me.client_relationship,
            description=me.description,
            status=me.status,
            profile_pic_url=API_CONFIG['BASE_URL'] + me.profile_pic_url,
            qrcode_url=(API_CONFIG['BASE_URL'] + f"/media/qrcodes/M{me.token}.png"),
            id=me.id,
            token=me.token,
            created_at=me.created_at,
            updated_at=me.updated_at,
            visitors=me.visitors,
        )



# from utils.database import SessionLocal
# from building.database import models
#
# database = SessionLocal()
# try:
#     service = MemberService(database)
    #     data = MemberModel(
    #         user_id=1,
    #         client_id=1,
    #         doc_id="110100692835M",
    #         apartment_id=1,
    #         name="Teste",
    #         surname="Mula",
    #         phone="878201953",
    #         email="email",
    #         client_relationship="Filho",
    #         description="Cliente membo de teste"
    #     )
    #     service.create(data)

    # member = service.find_member(1)
    # me, ap = member
    # print('Member: ', me)
    # print('Apartment: ', ap)

# finally:
#     database.close()
