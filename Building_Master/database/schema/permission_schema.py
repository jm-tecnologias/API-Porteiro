from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey


class PermissionSchema(Base):
    __tablename__ = "permission"
    __table_args__ = {
        "schema": "master_building",
    }
    id = Column("id", Integer, primary_key=True, index=True)
    module = Column("module", String(50), nullable=False)
    action = Column("action", String(50), nullable=False)
    code = Column("code", String(50), nullable=False, unique=True)
    is_active = Column("is_active", Boolean, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, module: str, action: str, code: str):
        self.module = module
        self.action = action
        self.code = code
