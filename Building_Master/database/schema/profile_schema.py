from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean


class ProfileSchema(Base):
    __tablename__ = "profile"
    __table_args__ = {
        "schema": "master_building",
    }
    id = Column("id", Integer, primary_key=True, index=True)
    profile = Column("profile", String(100), nullable=False)
    description = Column("description", String(1000), nullable=True)
    is_active = Column("is_active", Boolean, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, profile: str, description: str | None):
        self.profile = profile
        self.description = description
