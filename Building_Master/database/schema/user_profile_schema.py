from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, Boolean, ForeignKey


class UserProfileSchema(Base):
    __tablename__ = "user_profile"
    __table_args__ = {
        "schema": "master_building",
    }
    profile_id = Column("profile_id", Integer, ForeignKey("master_building.profile.id"), nullable=False, primary_key=True,)
    user_id = Column("user_id", Integer, ForeignKey("master_building.user.id"), nullable=False, primary_key=True,)
    is_active = Column("is_active", Boolean, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, profile_id: int, user_id: int):
        self.profile_id = profile_id
        self.user_id = user_id
