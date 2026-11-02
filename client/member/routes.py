from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

# from building.auth.user.employee.permissions import require_permission
from client.member.model import MemberResponse, MemberModel
from client.member.service import MemberService
from Building_Master.database.tenant_database import get_slave_database

admin_member_router = APIRouter(prefix='/member', tags=['Members'])


def get_service(database: Session = Depends(get_slave_database)) -> MemberService:
    return MemberService(database)


@admin_member_router.post('/create', response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
async def create(model: MemberModel, service: MemberService = Depends(get_service),
                 # current_user=Depends(require_permission('MEMBER:CREATE'))
                 ) -> MemberResponse:
    return service.create(model)


@admin_member_router.patch('/update/{member_id}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def update(member_id: int, model: MemberModel, service: MemberService = Depends(get_service),
                 # current_user=Depends(require_permission('MEMBER:UPDATE'))
                 ) -> MemberResponse:
    return service.update(member_id, model)


@admin_member_router.get('/get/members/{client_id}', response_model=list[MemberResponse],
                         status_code=status.HTTP_200_OK)
async def get_members(client_id: int, service: MemberService = Depends(get_service),
                      # current_user=Depends(require_permission('MEMBER:READ'))
                      ) -> list[MemberResponse]:
    return service.get_members(client_id)


# ==============================
# get member for portaria
# ==============================
@admin_member_router.get('/scan/{token}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def scan_member(token: str, service: MemberService = Depends(get_service),
                      # current_user=Depends(require_permission('MEMBER:READ'))
                      ) -> MemberResponse:
    return service.scan_member(token)


@admin_member_router.get('/get-member/{member_id}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def find_member_by_id(member_id: int, service: MemberService = Depends(get_service),
                            # current_user=Depends(require_permission('MEMBER:READ'))
                            ) -> MemberResponse:
    return service.find_member_by_id(member_id)
