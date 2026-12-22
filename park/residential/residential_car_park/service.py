from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from park.database.schema import ResidentialCarParkSchema
from park.residential.residential_car_park.dao import ResidentialCarParkDAO
from park.residential.residential_car_park.model import ResidentialCarParkResponse, ResidentialCarParkCreate


class ResidentialCarParkService:
    def __init__(self, database: Session):
        self.dao = ResidentialCarParkDAO(database)

    def create(self, model: ResidentialCarParkCreate) -> ResidentialCarParkResponse:
        car_park = self.dao.find_by_name(model.name)
        if car_park:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Park Already Exist!')
        new_car_park = ResidentialCarParkSchema(
            name=model.name,
            building_id=model.building_id,
            description=model.description
        )
        try:
            return self.dao.create(new_car_park)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail='Data Structure Not Valid!')

    def list_all(self) -> list[ResidentialCarParkResponse]:
        return self.dao.find_all()

    def get_park_by_building_id(self, building_id: int) -> ResidentialCarParkResponse:
        return self.dao.find_park_by_building_id(building_id)
