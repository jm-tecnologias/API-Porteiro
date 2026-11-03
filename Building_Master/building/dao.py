from sqlalchemy.orm import Session


from Building_Master.database.schema.building_schema import BuildingSchema
from utils.baseDao import BaseDAO


class BuildingDAO(BaseDAO[BuildingSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=BuildingSchema
        )
