from sqlalchemy.orm import Session

from building.database.schemas import CategorySchema
from utils.baseDao import BaseDAO


class CategoryDAO(BaseDAO[CategorySchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=CategorySchema
        )
        