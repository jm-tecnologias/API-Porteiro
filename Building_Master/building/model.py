from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from Building_Master.building.address.model import AddressResponse
from Building_Master.building.contact.model import ContactResponse


# ============================================================
# CONFIGURAÇÃO BASE
# ============================================================

class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# 1. BUILDING
# ============================================================

class BuildingCreate(SchemaBase):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class BuildingUpdate(SchemaBase):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class BuildingResponse(BuildingCreate):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    address: Optional[AddressResponse] = None
    contacts: list[ContactResponse] = Field(default_factory=list)


