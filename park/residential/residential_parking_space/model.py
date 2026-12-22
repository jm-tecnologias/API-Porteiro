from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# ResidentialParkingSpace
# ============================================================

class ResidentialParkingSpaceCreate(SchemaBase):
    floor: str
    number: str
    type: Optional[str] = None
    residential_car_park_id: int


class ResidentialParkingSpaceUpdate(SchemaBase):
    floor: Optional[str] = None
    number: Optional[str] = None
    type: Optional[str] = None
    is_active: Optional[bool] = None


class ResidentialParkingSpaceResponse(SchemaBase):
    id: int
    floor: Optional[str] = None
    number: Optional[str] = None
    type: Optional[str] = None
    residential_car_park_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
