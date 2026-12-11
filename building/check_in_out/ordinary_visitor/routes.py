from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.user.permissions import require_permission
from Building_Master.connection_access.tenant_database import get_slave_database
from building.check_in_out.ordinary_visitor.service import OrdinaryVisitorService

admin_ordinary_visitor_router = APIRouter(prefix='/ordinary-visitor', tags=['Ordinary Visitor'])


def get_service(database: Session = Depends(get_slave_database)) -> OrdinaryVisitorService:
    return OrdinaryVisitorService(database)