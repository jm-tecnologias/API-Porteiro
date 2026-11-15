from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# CATEGORY
# ============================================================

class CategoryCreate(SchemaBase):
    group: str
    type: str
    price: float
    is_active: bool = True


class CategoryUpdate(SchemaBase):
    group: Optional[str] = None
    type: Optional[str] = None
    price: Optional[float] = None
    is_active: Optional[bool] = None


class CategoryResponse(SchemaBase):
    id: int
    group: str
    type: str
    price: float
    is_active: bool
    created_at: datetime
    updated_at: datetime
