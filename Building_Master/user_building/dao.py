from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.database.schema import UserBuildingSchema
from utils.baseDao import BaseDAO


class UserBuildingDAO(BaseDAO[UserBuildingSchema]):
    def __init__(self, database: Session):
        super().__init__(database=database, model=UserBuildingSchema)

    def list_associations(self, user_id: int) -> list[UserBuildingSchema]:
        stmt = (select(UserBuildingSchema)
                .filter(UserBuildingSchema.is_active == 1)
                .where(UserBuildingSchema.user_id == user_id))
        return list(self.database.scalars(stmt).all())
    