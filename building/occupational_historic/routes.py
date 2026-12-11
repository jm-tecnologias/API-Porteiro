from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.user.permissions import require_permission
from building.occupational_historic.model import HistoricResponse, HistoricApartmentResponse, HistoricModel
from building.occupational_historic.service import HistoricService
from Building_Master.connection_access.tenant_database import get_slave_database

admin_historic_router = APIRouter(prefix='/historic', tags=['Histories'])


def get_service(database: Session = Depends(get_slave_database)) -> HistoricService:
    return HistoricService(database)


@admin_historic_router.post('/create', response_model=HistoricResponse, status_code=status.HTTP_201_CREATED)
async def create(model: HistoricModel, service: HistoricService = Depends(get_service),
                 # current_user=Depends(require_permission('HISTORIC:CREATE'))
                 ) -> HistoricResponse:
    return service.create(model)


@admin_historic_router.patch('/update/{created_at}', response_model=HistoricResponse, status_code=status.HTTP_200_OK)
async def update(created_at: str, model: HistoricModel, service: HistoricService = Depends(get_service),
                 # current_user=Depends(require_permission('HISTORIC:UPDATE'))
                 ) -> HistoricResponse:
    return service.update(created_at, model)


@admin_historic_router.get('/list-all/{client_id}', response_model=list[HistoricApartmentResponse],
                           status_code=status.HTTP_200_OK)
async def get_historic(client_id: int, service: HistoricService = Depends(get_service),
                       # current_user=Depends(require_permission('HISTORIC:READ'))
                       ) -> list[HistoricApartmentResponse]:
    return service.list_client_historic(client_id)
