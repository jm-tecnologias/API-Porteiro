from datetime import datetime, date, time
from sqlalchemy import Column, Integer, String, DateTime, Date, Time, Boolean, ForeignKey, Numeric
from sqlalchemy.orm import relationship

from building.database.base import Base


# from park.database.base import Base


class CommercialCarParkSchema(Base):
    __tablename__ = 'commercial_car_park'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column("name", String(50), nullable=True)
    description = Column("description", String(1000), nullable=True)
    building_id = Column("building_id", Integer, nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    parking_spaces = relationship(
        "CommercialParkingSpaceSchema",
        back_populates="commercial_car_park",
        order_by="CommercialParkingSpaceSchema.id.asc()",
        cascade="all, delete-orphan",
    )

    def __init__(self, name: str, description: str, building_id: int):
        self.name = name
        self.description = description
        self.building_id = building_id


class CommercialParkingSpaceSchema(Base):
    __tablename__ = 'commercial_parking_space'
    id = Column(Integer, primary_key=True, autoincrement=True)
    floor = Column("floor", String(6), nullable=True)
    number = Column("number", String(6), nullable=False)
    type = Column("type", String(7), nullable=True)  # VIP or Normal
    commercial_car_park_id = Column("commercial_car_park_id", Integer, ForeignKey('commercial_car_park.id'), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    commercial_car_park = relationship(
        "CommercialParkSchema",
        back_populates="parking_spaces",
    )

    def __init__(self, floor: str, number: str, type: str, commercial_park_id: int):
        self.floor = floor
        self.number = number
        self.type = type
        self.commercial_park_id = commercial_park_id


class CommercialParkingSchema(Base):
    __tablename__ = 'commercial_parking'
    plate_number = Column("plate_number", String(50), nullable=False)
    commercial_parking_space_id = Column("commercial_parking_space_id", Integer, ForeignKey('commercial_parking_space.id'), nullable=False)
    date_in = Column("date_in", Date, nullable=False, default=date.today())
    time_in = Column("time_in", Time, nullable=False, default=datetime.now().time())
    date_out = Column("date_out", Date, nullable=False, default=date.today(), onupdate=date.today())
    time_out = Column("time_out", Time, nullable=False, default=datetime.now().time(), onupdate=datetime.now().time())
    balance = Column('balance', Numeric(8, 2), nullable=False, default=0)

    def __init__(self, plate_number: str, commercial_vaga_id: int, balance: float | None):
        self.plate_number = plate_number
        self.commercial_vaga_id = commercial_vaga_id
        self.balance = balance
