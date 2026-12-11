from sqlalchemy.orm import Session

from Building_Master.plan.dao import PlanDAO
from Building_Master.plan.model import PlanResponse


class PlanService:
    def __init__(self, database: Session):
        self.dao = PlanDAO(database)

    def list_all(self) -> list[PlanResponse]:
        return self.dao.find_all()
