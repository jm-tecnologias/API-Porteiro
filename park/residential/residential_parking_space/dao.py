from sqlalchemy import select
from sqlalchemy.orm import Session

from park.database.schema import ResidentialParkingSpaceSchema
from utils.baseDao import BaseDAO


class  ResidentialParkingSpaceDAO(BaseDAO[ResidentialParkingSpaceSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ResidentialParkingSpaceSchema
        )

    def list_spaces_by_park(self, park_id) -> list[ResidentialParkingSpaceSchema]:
        stmt = (select(ResidentialParkingSpaceSchema)
                .where( ResidentialParkingSpaceSchema.residential_car_park_id == park_id))
        return list(self.database.scalars(stmt).all())
