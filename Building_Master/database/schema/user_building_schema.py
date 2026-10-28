from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Boolean


class UserBuildingsSchema(Base):
    __tablename__ = 'user_buildings'
    __table_args__ = {
        "schema": "master_building",
    }
    user_id = Column(Integer, ForeignKey("user.id"), primary_key=True, nullable=False)
    building_id = Column(Integer, ForeignKey("master_building.building.id"), primary_key=True, nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, user_id: int, building_id: int):
        self.user_id = user_id
        self.building_id = building_id

