from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.utils.baseDao import BaseDAO
from Building_Master.database.schema.building_schema import ContactSchema


class ContactDAO(BaseDAO[ContactSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ContactSchema
        )

    def list_contacts(self, building_id: int, skip: int = 0, limit: int = 100) -> list[ContactSchema]:
        stmt = (select(ContactSchema).offset(skip).limit(limit)
                .order_by(ContactSchema.id)
                .where(ContactSchema.building_id == building_id))
        return list(self.database.scalars(stmt).all())
