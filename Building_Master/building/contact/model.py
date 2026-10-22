from typing import Optional

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# ============================================================
# CONFIGURAÇÃO BASE
# ============================================================

class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

# ============================================================
# CONTACT
# ============================================================


class ContactCreate(SchemaBase):
    phone: Optional[str] = None
    email: Optional[str] = None
    website: Optional[str] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = True


class ContactUpdate(SchemaBase):
    phone: Optional[str] = None
    email: Optional[str] = None
    website: Optional[str] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = True


class ContactResponse(ContactCreate):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
