from pydantic import BaseModel

from building.apartment.model import ApartmentResponse
from client.member.model import MemberResponse
from client.member.visitor.model import VisitorResponse


class VisitorMemberApartmentResponse(BaseModel):
    visitor: VisitorResponse
    member: MemberResponse
    apartment: ApartmentResponse


class VisitorMemberResponse(BaseModel):
    visitor: VisitorResponse
    member: MemberResponse
