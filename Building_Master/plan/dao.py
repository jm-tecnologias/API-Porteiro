from sqlalchemy.orm import Session

from Building_Master.database.schema import PlanSchema
from utils.baseDao import BaseDAO


class PlanDAO(BaseDAO[PlanSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=PlanSchema
        )
