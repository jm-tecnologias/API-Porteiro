from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.auth.user.permissions import require_permission
from building.check_in_out.member.model import MemberCheckInOutResponse, MemberCheckInOutModel
from building.check_in_out.member.service import MemberCheckInOutService
from Building_Master.database.tenant_database import get_slave_database

admin_member_checkInOut_router = APIRouter(prefix='/check-in-out/member',
                                           tags=['Member-Check In-Out'])


def get_service(database: Session = Depends(get_slave_database)) -> MemberCheckInOutService:
    return MemberCheckInOutService(database)


@admin_member_checkInOut_router.post('/register', response_model=MemberCheckInOutResponse,
                                     status_code=status.HTTP_201_CREATED)
async def create(model: MemberCheckInOutModel,
                 service: MemberCheckInOutService = Depends(get_service),
                 # current_user=Depends(require_permission('MEMBER_CHECK_IN_OUT:CREATE'))
                 ) -> MemberCheckInOutResponse:
    return service.create(model)
