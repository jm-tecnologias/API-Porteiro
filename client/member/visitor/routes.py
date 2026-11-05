from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session

# from building.auth.user.employee.permissions import require_permission
from client.member.visitor.VisitorMemberApartmentResponse import VisitorMemberApartmentResponse, \
    VisitorMemberResponse
from client.member.visitor.model import VisitorResponse, VisitorModel
from client.member.visitor.service import VisitorService
from Building_Master.database.tenant_database import get_slave_database

admin_visitor_router = APIRouter(prefix='/visitor', tags=['Visitors'])


def get_service(database: Session = Depends(get_slave_database)) -> VisitorService:
    return VisitorService(database)


@admin_visitor_router.post('/create', response_model=VisitorResponse, status_code=status.HTTP_200_OK)
async def create(model: VisitorModel, service: VisitorService = Depends(get_service)) -> VisitorResponse:
    return service.create(model)


# ==============================
# scan visitor for portaria
# ==============================
@admin_visitor_router.get('/scan/{token}', response_model=VisitorResponse,
                          status_code=status.HTTP_200_OK)
async def get_visitor(token: str,
                      service: VisitorService = Depends(get_service),
                      # current_user=Depends(require_permission('VISITOR:READ'))
                      ) -> VisitorResponse:
    return service.scan_visitor(token)


@admin_visitor_router.get('/list', response_model=list[VisitorMemberResponse], status_code=status.HTTP_200_OK)
async def list_all_visitors(req: Request, service: VisitorService = Depends(get_service),
                            # current_user=Depends(require_permission('VISITOR:READ'))
                            ) -> list[VisitorMemberResponse]:
    return service.list_all(str(req.base_url))
