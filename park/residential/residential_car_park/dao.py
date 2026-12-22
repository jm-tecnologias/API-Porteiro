from sqlalchemy import select
from sqlalchemy.orm import Session

from park.database.schema import ResidentialCarParkSchema
from utils.baseDao import BaseDAO


class ResidentialCarParkDAO(BaseDAO[ResidentialCarParkSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ResidentialCarParkSchema
        )

    def find_park_by_building_id(self, building_id: int) -> ResidentialCarParkSchema:
        stmt = select(ResidentialCarParkSchema).where(ResidentialCarParkSchema.building_id == building_id)
        return self.database.scalar(stmt)

