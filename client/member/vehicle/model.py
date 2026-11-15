from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class VehicleCreate(SchemaBase):
    client_id: int
    mark: str
    model: str
    plate_number: str
    description: Optional[str] = None
    is_active: bool = True


class VehicleUpdate(SchemaBase):
    mark: Optional[str] = None
    model: Optional[str] = None
    plate_number: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class VehicleResponse(SchemaBase):
    id: int
    client_id: int
    mark: str
    model: str
    plate_number: str
    description: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
