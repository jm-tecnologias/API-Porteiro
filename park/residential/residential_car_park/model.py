from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# ResidentialCarPark
# ============================================================

class ResidentialCarParkCreate(SchemaBase):
    name: str
    description: Optional[str] = None
    building_id: int
    is_active: bool = True


class ResidentialCarParkUpdate(SchemaBase):
    name: Optional[str] = None
    description: Optional[str] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = None


class ResidentialCarParkResponse(SchemaBase):
    id: int
    name: str
    description: Optional[str] = None
    building_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
