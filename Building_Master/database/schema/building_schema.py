from sqlalchemy.orm import relationship
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean

from Building_Master.database.base import Base


class BuildingSchema(Base):
    __tablename__ = "building"
    __table_args__ = {
        "schema": "master_building",
    }
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String(30), nullable=False)
    description = Column("description", String(1000), nullable=True)
    is_active = Column("is_active", Boolean, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    # address = relacao com endereco(relacao um para um)
    address = relationship(
        "AddressSchema",
        back_populates="building",
        order_by="AddressSchema.id.asc()",
        cascade="all, delete-orphan",
    )
    contacts = relationship(
        "ContactSchema",
        back_populates="building",
        order_by="ContactSchema.id.asc()",
        cascade="all, delete-orphan",
    )
    departments = relationship(
        "DepartmentSchema",
        back_populates="building",
        order_by="DepartmentSchema.id.asc()",
        cascade="all, delete-orphan",
    )
    employees = relationship(
        "EmployeeSchema",
        back_populates="building",
        order_by="EmployeeSchema.id.asc()",
        cascade="all, delete-orphan",
    )

    def __init__(self, name: str, description: str | None):
        self.name = name
        self.description = description


class ContactSchema(Base):
    __tablename__ = 'contact'
    id = Column(Integer, primary_key=True, autoincrement=True)
    phone = Column("phone", String(30), nullable=False, unique=True)
    email = Column("email", String(50), nullable=True)
    website = Column("website", String(100), nullable=True)
    building_id = Column("building_id", Integer, ForeignKey("master_building.building.id"), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    building = relationship(
        "BuildingSchema",
        back_populates="contacts",
    )

    def __init__(self, phone: str, email: str | None, website: str | None, building_id: int):
        self.phone = phone
        self.email = email
        self.website = website
        self.building_id = building_id


class AddressSchema(Base):
    __tablename__ = 'address'

    id = Column(Integer, primary_key=True, autoincrement=True)
    province = Column("province", String(40), nullable=False)
    city = Column("city", String(40), nullable=False)
    nearby_hood = Column("nearby_hood", String(100), nullable=True)
    avenue = Column("avenue", String(100), nullable=True)
    number = Column("number", String(60), nullable=True)
    building_id = Column("building_id", Integer, ForeignKey("master_building.building.id"), nullable=False)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    building = relationship(
        "BuildingSchema",
        back_populates="address",
    )

    def __init__(self, building_id: int, province: str, city: str, nearby_hood: str | None, avenue: str | None,
                 number: int | None):
        self.building_id = building_id
        self.province = province
        self.city = city
        self.nearby_hood = nearby_hood
        self.avenue = avenue
        self.number = number

