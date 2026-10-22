from datetime import datetime

from pydantic import BaseModel


class UserProfileModel(BaseModel):
    profile_id: int | None = None
    employee_user_id: int | None = None
    is_active: bool | None = None


class UserProfileEmployeeResponse(UserProfileModel):
    id: int
    created_at: datetime
    updated_at: datetime
