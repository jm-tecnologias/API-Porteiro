from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# VehicleParkingSpace
# ============================================================

class VehicleParkingSpaceCreate(SchemaBase):
    residential_parking_space_id: int
    vehicle_id: int


class VehicleParkingSpaceUpdate(SchemaBase):
    residential_parking_space_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    is_active: Optional[bool] = None


class VehicleParkingSpaceResponse(SchemaBase):
    residential_parking_space_id: int
    vehicle_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
