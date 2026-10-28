from sqlalchemy.orm import relationship


from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean


class UserSchema(Base):
    __tablename__ = 'user'
    __table_args__ = {
        "schema": "master_building",
    }
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column("username", String(15), nullable=False)
    password = Column("password", String(500), nullable=False)
    description = Column("description", String(1000), nullable=True)
    employee_id = Column("employee_id", Integer, ForeignKey("master_building.employee.id"), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    histories = relationship(
        "UserHistorySchema",
        back_populates="user",
        order_by="UserHistorySchema.id.asc()",
        cascade="all, delete-orphan",
    )

    def __init__(
            self,
            username: str,
            password: str,
            employee_id: int,
            description: str | None = None
    ):
        self.username = username
        self.password = password
        self.description = description
        self.employee_id = employee_id


class UserHistorySchema(Base):
    __tablename__ = "user_history"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    user_id = Column("user_id", Integer, ForeignKey("master_building.user.id"), nullable=False)
    action = Column("action", String(50), nullable=False)
    accessed_at = Column("accessed_at", DateTime, default=datetime.now, nullable=False)
    user = relationship(
        "UserSchema",
        back_populates="histories",
    )

    def __init__(self, user_id, action):
        self.user_id = user_id
        self.action = action
