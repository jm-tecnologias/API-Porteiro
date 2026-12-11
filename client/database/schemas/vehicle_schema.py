from sqlalchemy.orm import relationship
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean

from building.database.base import Base


class VehicleSchema(Base):
    __tablename__ = 'vehicle'
    id = Column(Integer, primary_key=True, autoincrement=True)
    client_id = Column("client_id", Integer, ForeignKey('member.id'), nullable=False)
    mark = Column("mark", String(50), nullable=True)
    model = Column("model", String(50), nullable=True)
    plate_number = Column("plate_number", String(50), nullable=True)
    description = Column("description", String(1000), nullable=True)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    member = relationship(
        "MemberSchema",
        back_populates="vehicles",
    )

    def __init__(self, client_id: int, mark: str, model: str, plate_number: str, description: str):
        self.client_id = client_id
        self.mark = mark
        self.model = model
        self.plate_number = plate_number
        self.description = description
