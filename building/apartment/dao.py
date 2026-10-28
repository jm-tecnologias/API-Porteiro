from sqlalchemy import select
from sqlalchemy.orm import Session

from building.database.schemas import HistoricSchema
from building.database.schemas.apartment_schema import ApartmentSchema
from utils.baseDao import BaseDAO


class ApartmentDAO(BaseDAO[ApartmentSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=ApartmentSchema
        )

    # def find_by_number(self, number: str, building_id: int) -> ApartmentSchema:
    #     stmt = select(self.model).where(self.model.number == number).where(self.model.building_id == building_id)
    #     return self.database.scalar(stmt)

    def get_apartment(self, client_id: int):
        stmt = (select(ApartmentSchema, HistoricSchema)
                .join(HistoricSchema, ApartmentSchema.id == HistoricSchema.apartment_id)
                .where(HistoricSchema.client_id == client_id).order_by(HistoricSchema.created_at.asc())
                )
        return self.database.scalar(stmt)


