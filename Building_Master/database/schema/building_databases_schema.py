from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, Boolean

from Building_Master.database.base import Base


class BuildingDatabasesSchema(Base):
    __tablename__ = 'building_databases'
    # __table_args__ = {
    #     "schema": "master_building",
    # }
    building_id = Column("building_id", Integer, ForeignKey("building.id"), nullable=False, primary_key=True)
    database_name = Column("database_name", String(100), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, building_id: int, database_name: str, connection_config_id: int):
        self.building_id = building_id
        self.database_name = database_name
        self.connection_config_id = connection_config_id
