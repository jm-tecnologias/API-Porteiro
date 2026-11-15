
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Numeric

from building.database.base import Base


class CategorySchema(Base):
    __tablename__ = 'category'
    id = Column(Integer, primary_key=True, autoincrement=True)
    group = Column("group", String(10), nullable=False)
    type = Column("type", String(30), nullable=True)
    price = Column("price", Numeric(8, 2), nullable=False, default=0)
    # building_id = Column(Integer, ForeignKey("master_building.building.id"), nullable=False,)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, group: str, type: str, price: float):
        self.group = group
        self.type = type
        self.price = price
