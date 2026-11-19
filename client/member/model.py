from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, computed_field, field_serializer

from client.member.vehicle.model import VehicleResponse
from client.member.visitor.model import VisitorResponse
from utils.apiConfig import API_CONFIG


class MemberModel(BaseModel):
    user_id: Optional[int] = None
    client_id: Optional[int] = None
    apartment_id: Optional[int] = None
    doc_id: Optional[str] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    client_relationship: Optional[str] = None
    description: Optional[str] = None
    status: Optional[bool] = None
    profile_pic_url: Optional[str] = None


class MemberResponse(MemberModel):
    id: Optional[int] = None
    token: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    vehicles: list[VehicleResponse] = Field(default_factory=list)
    visitors: list[VisitorResponse] = Field(default_factory=list)

    model_config = ConfigDict(
        from_attributes=True
    )

    @field_serializer('profile_pic_url')
    def serialize_profile_pic_url(self, value: Optional[str]) -> Optional[str]:
        if value:
            return f"{API_CONFIG['BASE_URL']}{value}"
        return None

    @computed_field
    @property
    def qrcode_url(self) -> Optional[str]:
        if self.token:
            return f"{API_CONFIG['BASE_URL']}/media/qrcodes/M{self.token}.png"
        return None
