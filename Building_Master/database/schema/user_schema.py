from sqlalchemy.orm import relationship


from Building_Master.database.base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean


class UserSchema(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column("username", String(15), nullable=False)
    password = Column("password", String(500), nullable=False)
    name = Column("name", String(30), nullable=False)
    surname = Column("surname", String(50), nullable=False)
    flag = Column("flag", String(8), nullable=False)  # employee or client
    role = Column("role", String(20), nullable=True)  # Administrador/Gatekeeper/etc...
    description = Column("description", String(1000), nullable=True)
    building_id = Column("building_id", Integer, ForeignKey("building.id"), nullable=False)
    member_id = Column('member_id', Integer, nullable=True, default=0)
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
            name: str,
            surname: str,
            flag: str,
            role: str,
            building_id: int,
            member_id: int | None = None,
            description: str | None = None
    ):
        self.username = username
        self.password = password
        self.name = name
        self.surname = surname
        self.flag = flag
        self.role = role
        self.member_id = member_id
        self.building_id = building_id
        self.description = description


class UserHistorySchema(Base):
    __tablename__ = "user_history"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    user_id = Column("user_id", Integer, ForeignKey("user.id"), nullable=False)
    action = Column("action", String(50), nullable=False)
    accessed_at = Column("accessed_at", DateTime, default=datetime.now, nullable=False)
    user = relationship(
        "UserSchema",
        back_populates="histories",
    )

    def __init__(self, user_id, action):
        self.user_id = user_id
        self.action = action
