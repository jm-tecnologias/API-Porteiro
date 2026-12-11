from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# SCHOOL
# ============================================================

class UserBuildingCreate(SchemaBase):
    user_id: int
    building_id: int
    is_active: bool = True


class UserBuildingUpdate(SchemaBase):
    user_id: Optional[int] = None
    building_id: Optional[int] = None
    is_active: Optional[bool] = None


class UserBuildingResponse(SchemaBase):
    user_id: int
    building_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

