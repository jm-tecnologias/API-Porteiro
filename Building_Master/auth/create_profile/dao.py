from sqlalchemy.orm import Session

from Building_Master.database.schema.profile_schema import ProfileSchema
from utils.baseDao import BaseDAO


class ProfileDAO(BaseDAO[ProfileSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ProfileSchema
        )
