from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.database.schema import BuildingDatabasesSchema, UserBuildingSchema
from utils.baseDao import BaseDAO


class BuildingDatabaseDAO(BaseDAO[BuildingDatabasesSchema]):
    def __init__(self, database: Session):
        super().__init__(database=database, model=BuildingDatabasesSchema)

    def find_config(self, database_name: str, user_id):
        stmt = (select(BuildingDatabasesSchema, UserBuildingSchema)
                .join(UserBuildingSchema, BuildingDatabasesSchema.building_id == UserBuildingSchema.building_id)
                .filter(BuildingDatabasesSchema.database_name.like(f"{database_name}%"))
                .filter(BuildingDatabasesSchema.is_active.is_(True))
                .where(UserBuildingSchema.user_id == user_id))
        return self.database.execute(stmt).first()
