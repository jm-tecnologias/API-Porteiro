from sqlalchemy.orm import relationship
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Numeric

from Building_Master.database.base import Base


class PlanSchema(Base):
    __tablename__ = "plan"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    type = Column("type", String(50), nullable=False)
    range = Column("range", Integer, nullable=False)
    price = Column("price", Numeric(8, 2), nullable=False, default=0)
    description = Column("description", String(1000), nullable=True)
    is_active = Column("is_active", Boolean, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    # buildings = relationship(
    #     "BuildingSchema",
    #     back_populates="plan",
    #     order_by="BuildingSchema.id.asc()",
    #     cascade="all, delete-orphan",
    # )

    def __init__(self, type: str, range: int, price: float, description: str):
        self.type = type
        self.range = range
        self.price = price
        self.description = description
