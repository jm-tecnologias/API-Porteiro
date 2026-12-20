from sqlalchemy.orm import Session

from park.database.schema import ResidentialCarParkSchema
from utils.baseDao import BaseDAO


class ResidentialCarParkDAO(BaseDAO[ResidentialCarParkSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ResidentialCarParkSchema
        )
