from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ============================================================
# SCHOOL
# ============================================================

class BuildingDatabaseCreate(SchemaBase):
    building_id: int
    database_name: str
    is_active: bool = True


class BuildingDatabaseUpdate(SchemaBase):
    building_id: Optional[int] = None
    database_name: Optional[str] = None
    is_active: Optional[bool] = None


class BuildingDatabaseResponse(SchemaBase):
    building_id: int
    database_name: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

