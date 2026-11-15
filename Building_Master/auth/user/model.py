from __future__ import annotations
from typing import Optional
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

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
    name: Optional[str] = None
    surname: Optional[str] = None
    flag: Optional[str] = None
    role: Optional[str] = None
    member_id: Optional[int] = None
    building_id: Optional[int] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class UserUpdate(SchemaBase):
    username: Optional[str] = None
    password: Optional[str] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    flag: Optional[str] = None
    role: Optional[str] = None
    member_id: Optional[int] = None
    building_id: Optional[int] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class UserResponse(SchemaBase):
    id: int
    username: str
    name: str
    surname: str
    flag: str
    role: str
    member_id: int
    building_id: int
    description: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class LoginTokenResponse(SchemaBase):
    access_token: Optional[str] = None
    token_type: Optional[str] = "bearer"
    user: UserResponse
    # employee: EmployeeResponse
    # histories: list[UserHistoryResponse] = Field(default_factory=list)


# ============================================================
# 8. USER_HISTORY
# ============================================================

class UserHistoryCreate(SchemaBase):
    user_id: Optional[int] = None
    action: Optional[str] = None


class UserHistoryResponse(UserHistoryCreate):
    id: Optional[int] = None
    accessed_at: Optional[datetime] = None
