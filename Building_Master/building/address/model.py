
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# ============================================================
# CONFIGURAÇÃO BASE
# ============================================================

class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# 3. ADDRESS
# ============================================================

class AddressCreate(SchemaBase):
    province: Optional[str] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    avenue: Optional[str] = None
    number: Optional[str] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = True


class AddressUpdate(SchemaBase):
    province: Optional[str] = None
    city: Optional[str] = None
    neighborhood: Optional[str] = None
    avenue: Optional[str] = None
    number: Optional[str] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = True


class AddressResponse(AddressCreate):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
