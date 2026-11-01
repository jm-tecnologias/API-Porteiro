from sqlalchemy import select
from sqlalchemy.orm import Session

from building.database.schemas import MemberCheckInOutSchema
from utils.baseDao import BaseDAO


class MemberCheckInOutDAO(BaseDAO[MemberCheckInOutSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=MemberCheckInOutSchema
        )

    def get_check_in_outs(self, memer_id: int) -> list[MemberCheckInOutSchema]:
        stmt = select(MemberCheckInOutSchema).where(MemberCheckInOutSchema.member_id == memer_id)
        return list(self.database.scalars(stmt).all())
