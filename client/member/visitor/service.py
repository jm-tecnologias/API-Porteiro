from builtins import print

from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from building.apartment.model import ApartmentResponse
from client.member.model import MemberResponse
from client.member.visitor.VisitorMemberApartmentResponse import VisitorMemberApartmentResponse, \
    VisitorMemberResponse
from client.member.visitor.dao import VisitorDAO
from client.member.visitor.model import VisitorResponse, VisitorModel
from client.database.schemas import VisitorSchema
from utils.apiConfig import API_CONFIG
from utils.qrcode_service import QRCodeService


class VisitorService:
    def __init__(self, database: Session):
        self.dao = VisitorDAO(database)

    def create(self, visitor_model: VisitorModel) -> VisitorResponse:
        new = VisitorSchema(
            member_id=visitor_model.member_id,
            name=visitor_model.name,
            phone=visitor_model.phone,
            visitor_date=visitor_model.visitor_date,
            visitor_time=visitor_model.visitor_time,
            description=visitor_model.description,
        )

        try:
            new_visitor = self.dao.create(new)
            if new_visitor:
                QRCodeService.generate_qrcode('V', new_visitor.token)
            return new_visitor

        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                                detail='Was Not Possible To Add Data!')

    def scan_visitor(self, token: str) -> VisitorResponse:
        vi = self.dao.find_by_token(token)
        return VisitorResponse(
            member_id=vi.member_id,
            name=vi.name,
            phone=vi.phone,
            visitor_date=vi.visitor_date,
            visitor_time=vi.visitor_time,
            status=vi.status,
            description=vi.description,
            id=vi.id,
            token=vi.token,
            qrcode_url=(API_CONFIG['BASE_URL'] + f"/media/qrcodes/V{vi.token}.png"),
            created_at=vi.created_at,
            updated_at=vi.updated_at,
            # visitor_check_historic=vi.visitor_check_historic
        )

    def list_all(self, url_req: str) -> list[VisitorMemberResponse]:
        data = self.dao.list_all()
        lista = []
        for vi, me in data:
            lista.append(
                VisitorMemberResponse(
                    visitor=VisitorResponse(
                        member_id=vi.member_id,
                        name=vi.name,
                        phone=vi.phone,
                        visitor_date=vi.visitor_date,
                        visitor_time=vi.visitor_time,
                        status=vi.status,
                        description=vi.description,
                        id=vi.id,
                        token=vi.token,
                        barcode_url=(url_req.rstrip('/') + f"/media/qrcodes/V{vi.token}.png"),
                        created_at=vi.created_at,
                        updated_at=vi.updated_at,
                        # visitor_check_historic=vi.visitor_check_historic
                    ),
                    member=MemberResponse(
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
                        profile_pic_url=me.profile_pic_url,
                        # barcode_url
                        id=me.id,
                        token=me.token,
                        created_at=me.created_at,
                        updated_at=me.updated_at,
                        # visitors=me.visitors,
                        # checkedStatus=me.checkedStatus
                    )
                )
            )
        return lista



# from utils.database import SessionLocal
# from building.database import models
# database = SessionLocal()
# try:
#     service = VisitorService(database)
# #     model = VisitorModel(
# #         member_id=1,
# #         name='sdfgd Mula Jr.',
# #         phone='847100793',
# #         visitor_date='2026-09-24',
# #         visitor_time='16:00',
# #         description='Visita de uma Semana'
# #     )
# #     model = service.create(model)
# #     print(model)
# #     data = service.find_visitor(1)
# #     print(data)
#     print(service.list_all())
# finally:
#    database.close()
