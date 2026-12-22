from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from utils.base import Base


class ResidentialCarParkSchema(Base):
    __tablename__ = 'residential_car_park'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column("name", String(50), nullable=True)
    description = Column("description", String(1000), nullable=True)
    building_id = Column("building_id", Integer, nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    parking_spaces = relationship(
        "ResidentialParkingSpaceSchema",
        back_populates="residential_car_park",
        order_by="ResidentialParkingSpaceSchema.id.asc()",
        cascade="all, delete-orphan",
    )

    def __init__(self, name: str, description: str, building_id: int):
        self.name = name
        self.description = description
        self.building_id = building_id


class ResidentialParkingSpaceSchema(Base):
    __tablename__ = 'residential_parking_space'
    id = Column(Integer, primary_key=True, autoincrement=True)
    floor = Column("floor", String(6), nullable=True)
    number = Column("number", String(6), nullable=False)
    type = Column("type", String(7), nullable=True, default='Normal')  # VIP or Normal
    state = Column("state", String(20), nullable=False, default='Livre')
    residential_car_park_id = Column("residential_car_park_id", Integer, ForeignKey('residential_car_park.id'), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    residential_car_park = relationship(
        "ResidentialCarParkSchema",
        back_populates="parking_spaces",
    )

    def __init__(self, floor: str, number: str, type: str, residential_car_park_id: int):
        self.floor = floor
        self.number = number
        self.type = type
        self.residential_car_park_id = residential_car_park_id


class VehicleParkingSpaceSchema(Base):
    __tablename__ = 'vehicle_parking_space'
    residential_parking_space_id = Column("residential_parking_space_id", Integer, ForeignKey('residential_parking_space.id'), nullable=False, primary_key=True)
    vehicle_id = Column("vehicle_id", Integer, nullable=False, primary_key=True)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now, primary_key=True)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, residential_parking_space_id: int, vehicle_id: int):
        self.residential_parking_space_id = residential_parking_space_id
        self.vehicle_id = vehicle_id


class VehicleCheckInOutSchema(Base):
    __tablename__ = 'vehicle_check_in_out'
    vehicle_id = Column("vehicle_id", Integer, nullable=False, primary_key=True)
    state = Column("state", String(20), nullable=False, default='Check-in')  # Check Out
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now, primary_key=True)

    def __init__(self, vehicle_id: int, state: str):
        self.vehicle_id = vehicle_id
        self.state = state
