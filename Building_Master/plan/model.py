from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# CLIENT
# ============================================================

class PlanCreate(SchemaBase):
    type: str
    range: int
    price: float
    description: str


class PlanUpdate(SchemaBase):
    type: Optional[str] = None
    range: Optional[int] = None
    price: Optional[float] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class PlanResponse(SchemaBase):
    id: int
    type: str
    range: int
    price: float
    description: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
