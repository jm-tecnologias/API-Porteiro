from sqlalchemy.orm import relationship

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean

from building.database.base import Base


class ApartmentSchema(Base):
    __tablename__ = 'apartment'
    id = Column(Integer, primary_key=True, autoincrement=True)
    floor = Column("floor", String(6), nullable=True)
    number = Column("number", String(6), nullable=False)
    type = Column("type", String(30), nullable=True)
    description = Column("description", String(1000), nullable=True)
    building_id = Column("building_id", Integer, nullable=False)
    category_id = Column(Integer, ForeignKey("category.id"), nullable=False,)
    occupation_state = Column("occupation_state", String(20), nullable=False, default='Livre')
    status = Column("status", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, floor: str, number: str, type: str, description: str | None,
                 occupation_state: str, building_id: int, category_id: int):
        self.floor = floor
        self.number = number
        self.type = type
        self.occupation_state = occupation_state
        self.description = description
        self.building_id = building_id
        self.category_id = category_id
