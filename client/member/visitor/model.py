from datetime import datetime, date, time
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, computed_field

from utils.apiConfig import API_CONFIG


class VisitorModel(BaseModel):
    member_id: Optional[int] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    visitor_date: Optional[date] = None
    visitor_time: Optional[time] = None
    status: Optional[str] = None
    description: Optional[str] = None


class VisitorResponse(VisitorModel):
    id: Optional[int] = None
    token: Optional[str] = None

    @computed_field
    @property
    def qrcode_url(self) -> Optional[str]:
        if self.token:
            return f"{API_CONFIG['BASE_URL']}/media/qrcodes/V{self.token}.png"
        return None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    model_config = ConfigDict(
        from_attributes=True
    )
