from __future__ import annotations
from typing import Optional
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

from Building_Master.rh.employee.model import EmployeeResponse


# ============================================================
# CONFIGURAÇÃO BASE
# ============================================================


class SchemaBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
# ============================================================
# USER
# ============================================================


class UserCreate(SchemaBase):
    username: Optional[str] = None
    password: Optional[str] = None
    description: Optional[str] = None
    employee_id: Optional[int] = None
    is_active: Optional[bool] = True


class UserUpdate(SchemaBase):
    username: Optional[str] = None
    password: Optional[str] = None
    description: Optional[str] = None
    employee_id: Optional[int] = None
    is_active: Optional[bool] = True


class UserResponse(SchemaBase):
    id: int
    username: str
    description: str | None
    employee_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime


class LoginTokenResponse(SchemaBase):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
    employee: EmployeeResponse
    histories: list[UserHistoryResponse] = Field(default_factory=list)


# ============================================================
# 8. USER_HISTORY
# ============================================================

class UserHistoryCreate(SchemaBase):
    user_id: int = Field(gt=0)
    action: str = Field(min_length=1, max_length=255)


class UserHistoryResponse(UserHistoryCreate):
    id: int
    accessed_at: datetime
