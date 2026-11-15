from sqlalchemy.orm import Session

from building.category.dao import CategoryDAO
from building.category.model import CategoryResponse


class CategoryService:
    def __init__(self, database: Session):
        self.dao = CategoryDAO(database)

    def find_by_id(self, category_id: int) -> CategoryResponse:
        return self.dao.find_by_id(category_id)

    def list_all(self) -> list[CategoryResponse]:
        return self.dao.find_all()
