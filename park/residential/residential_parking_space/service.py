from builtins import type

from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from park.database.schema import ResidentialParkingSpaceSchema
from park.residential.residential_parking_space.dao import ResidentialParkingSpaceDAO
from park.residential.residential_parking_space.model import ResidentialParkingSpaceResponse, \
    ResidentialParkingSpaceCreate


class ResidentialParkingSpaceService:
    def __init__(self, database: Session):
        self.dao = ResidentialParkingSpaceDAO(database)

    def create(self, model: ResidentialParkingSpaceCreate) -> ResidentialParkingSpaceResponse:
        space = self.dao.find_by_number(model.number)
        if space:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Space Already Exist!')

        new_space = ResidentialParkingSpaceSchema(
            floor=model.floor,
            number=model.number,
            type=model.type,
            residential_car_park_id=model.residential_car_park_id
        )
        try:
            return self.dao.create(new_space)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail='Dara Structure Not Valid!')

    def list_all_park_spaces(self, park_id: int) -> list[ResidentialParkingSpaceResponse]:
        return self.dao.list_spaces_by_park(park_id)
