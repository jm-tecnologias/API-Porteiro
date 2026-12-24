from sqlalchemy.orm import Session

from park.database.schema import VehicleParkingSpaceSchema
from utils.baseDao import BaseDAO


class VehicleParkingSpaceDAO(BaseDAO[VehicleParkingSpaceSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=VehicleParkingSpaceSchema
        )
    