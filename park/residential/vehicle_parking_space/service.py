from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from park.database.schema import VehicleParkingSpaceSchema
from park.residential.vehicle_parking_space.dao import VehicleParkingSpaceDAO
from park.residential.vehicle_parking_space.model import VehicleParkingSpaceCreate, VehicleParkingSpaceResponse


class VehicleParkingSpaceService:
    def __init__(self, database: Session):
        self.dao = VehicleParkingSpaceDAO(database)

    def create(self, model: VehicleParkingSpaceCreate) -> VehicleParkingSpaceResponse:
        new_occupation = VehicleParkingSpaceSchema(
            residential_parking_space_id=model.residential_parking_space_id,
            vehicle_id=model.vehicle_id
        )
        try:
            return self.dao.create(new_occupation)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Data Structure Not Valid!')
