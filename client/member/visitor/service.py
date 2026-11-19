
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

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

    def invite_cancellation(self, visitor_id: int, visitor_data: VisitorModel) -> VisitorResponse:
        visitor = self.dao.find_by_id(visitor_id)

        if not visitor:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Visitor Not Found!')
        elif visitor.status != 'Esperando Check-In':
            raise HTTPException(status_code=status.HTTP_451_UNAVAILABLE_FOR_LEGAL_REASONS,
                                detail='Invite is no longer available for changes!')
        # Deve se verificar a data de visita tambem, porque o
        # convite ja pode ter expirado e ai nao deve nem pode ser cancelado
        data = visitor_data.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(visitor, field, value)
        try:
            return self.dao.update(visitor)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                                detail='Was Not Possible To Update Data!')

    def scan_visitor(self, token: str) -> VisitorResponse:
        return self.dao.find_by_token(token[1:])
        # return VisitorResponse(
        #     member_id=vi.member_id,
        #     name=vi.name,
        #     phone=vi.phone,
        #     visitor_date=vi.visitor_date,
        #     visitor_time=vi.visitor_time,
        #     status=vi.status,
        #     description=vi.description,
        #     id=vi.id,
        #     token=vi.token,
        #     qrcode_url=(API_CONFIG['BASE_URL'] + f"/media/qrcodes/V{vi.token}.png"),
        #     created_at=vi.created_at,
        #     updated_at=vi.updated_at,
        #     # visitor_check_historic=vi.visitor_check_historic
        # )

    def list_all(self) -> list[VisitorResponse]:
        return self.dao.find_all()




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
