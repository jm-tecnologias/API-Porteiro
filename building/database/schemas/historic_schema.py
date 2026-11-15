from sqlalchemy.orm import relationship

from building.database.base import Base
from datetime import datetime, date
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Date, Numeric


class HistoricSchema(Base):
    __tablename__ = 'historic'
    client_id = Column("client_id", Integer, nullable=False, primary_key=True)
    user_id = Column("user_id", Integer, nullable=False, primary_key=True)
    apartment_id = Column("apartment_id", Integer, nullable=False, primary_key=True)
    num_members = Column("num_members", Integer, nullable=False, default=1)
    occupational_date = Column("occupational_date", Date, nullable=False)
    final_date = Column("final_date", Date, nullable=True)
    price = Column("price", Numeric(8, 2), nullable=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now, primary_key=True)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    # client = relationship(
    #     "ClientSchema",
    #     back_populates="historical",
    # )

    def __init__(self, client_id: int, user_id: int, apartment_id: int, occupational_date: date,
                 final_date: date | None, price: float,
                 num_members: int | None = 1):
        self.client_id = client_id
        self.user_id = user_id
        self.apartment_id = apartment_id
        self.occupational_date = occupational_date
        self.final_date = final_date
        self.num_members = num_members
        self.price = price
