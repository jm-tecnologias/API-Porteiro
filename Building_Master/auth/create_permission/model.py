from datetime import datetime

from pydantic import BaseModel


class PermissionModel(BaseModel):
    module: str | None = None
    action: str | None = None
    code: str | None = None
    is_active: bool | None = None


class PermissionResponse(PermissionModel):
    id: int
    created_at: datetime
    updated_at: datetime
