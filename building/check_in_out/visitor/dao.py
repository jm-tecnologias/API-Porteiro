from sqlalchemy import select
from sqlalchemy.orm import Session

from building.database.schemas import VisitorCheckInOutSchema
from utils.baseDao import BaseDAO


class VisitorCheckInOutDAO(BaseDAO[VisitorCheckInOutSchema]):

    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=VisitorCheckInOutSchema)

    def get_visitor_check_in_outs(self, visitor_id: int) -> list[VisitorCheckInOutSchema]:
        stmt = select(VisitorCheckInOutSchema).where(VisitorCheckInOutSchema.visitor_id == visitor_id)
        return list(self.database.scalars(stmt).all())
