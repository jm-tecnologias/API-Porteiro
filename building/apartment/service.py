from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from Building_Master.database.master_database import MasterSessionLocal
from building.apartment.dao import ApartmentDAO
from building.apartment.model import ApartmentResponse, ApartmentModel
# from building.dao import BuildingDAO
from building.database.schemas.apartment_schema import ApartmentSchema


class ApartmentService:
    def __init__(self, database: Session):
        self.dao = ApartmentDAO(database)
        # self.dao_build = BuildingDAO(database)

    def create(self, ap: ApartmentModel) -> ApartmentResponse:
        # building = self.dao_build.find_by_id(ap.building_id)
        # if not building:
        #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Parent Data Not Found!')
        # apartment = self.dao.find_by_number(ap.number, ap.building_id)
        # if apartment:
        #     raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Apartment Number Already Exist!')
        new = ApartmentSchema(
            floor=ap.floor,
            number=ap.number,
            building_id=ap.building_id,
            category_id=ap.category_id,
            description=ap.description,
            occupation_state=ap.occupation_state,
            type=ap.type,
        )
        try:
            return self.dao.create(new)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail='Data Structure Not Valid!')

    def update(self, ap_id: int, ap_data: ApartmentModel) -> ApartmentResponse:
        apartment = self.dao.find_by_id(ap_id)
        if not apartment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Apartment Not Found!')
        data = ap_data.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(apartment, field, value)
        try:
            return self.dao.update(apartment)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Was Not Possible To Update Data!')

    def list_all(self) -> list[ApartmentResponse]:
        return self.dao.find_all()

    def get_apartment_by_client_id(self, client_id: int) -> ApartmentResponse:
        return self.dao.get_apartment(client_id)

    def get_apartment_by_id(self, apartment_id: int) -> ApartmentResponse:
        return self.dao.find_by_id(apartment_id)


# from building.database import models
# database = MasterSessionLocal()
# try:
#     service = ApartmentService(database)
#     ap = ApartmentModel(
#         floor="20",
#         number="A1",
#         type="T4",
#         description="Apartamento tipo 4 - Familia. todos quartos Suite, duas varandas, cozinha e copa. Sala de Jantar e de estar, um escritorio geral e um junto ao quarto peincipal",
#         building_id=1,
#     )
#     ap = service.create(ap)
#
# finally:
#     database.close()

# try:
#     service = ApartmentService(database)
#
#     apartments = service.list_all()
#     for ap in apartments:
#         print('Apartment Created')
#         print('ID: ', ap.id)
#         print('Floor: ', ap.floor)
#         print('Number: ', ap.number)
#         print('Type: ', ap.type)
#         print('Description: ', ap.description)
#         print('Building ID: ', ap.building_id)
#         print('Status: ', ap.status)
#         print('Created at: ', ap.created_at)
#         print('Updated at: ', ap.updated_at)
# finally:
#     database.close()

# try:
#     service = ApartmentService(database)
#     ap = ApartmentModel(
#         floor="5",
#         number="B222"
#     )
#     ap = service.update(2, ap)
#     print('Apartment Created')
#     print('ID: ', ap.id)
#     print('Floor: ', ap.floor)
#     print('Number: ', ap.number)
#     print('Type: ', ap.type)
#     print('Description: ', ap.description)
#     print('Building ID: ', ap.building_id)
#     print('Status: ', ap.status)
# finally:
#     database.close()
