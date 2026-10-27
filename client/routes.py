from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from building.auth.user.employee.permissions import require_permission
from building.client.model import ClientResponse, ClientModel, ClientWithMembersResponse
from building.client.service import ClientService
from building.database.database import get_slave_database
from Building_Master.database.tenant_database import get_slave_database

client_router = APIRouter(prefix='/building/clients', tags=['Buildings', 'Clients'])


# def get_service(database: Session = Depends(get_database)) -> ClientService:
#     return ClientService(database)


def get_service2(database: Session = Depends(get_slave_database)) -> ClientService:
    return ClientService(database)


# @client_router.post('/register', response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
# async def create(model: ClientModel, service: ClientService = Depends(get_service),
#                  current_user=Depends(require_permission('CLIENT:CREATE'))) -> ClientResponse:
#     return service.create(model)


# @client_router.patch('/update/{client_id}', response_model=ClientWithMembersResponse, status_code=status.HTTP_200_OK)
# async def update(client_id: int, model: ClientModel, service: ClientService = Depends(get_service),
#                  current_user=Depends(require_permission('CLIENT:UPDATE'))) -> ClientWithMembersResponse:
#     return service.update(client_id, model)


# @client_router.get('/list-all', response_model=list[ClientWithMembersResponse], status_code=status.HTTP_200_OK)
# async def get_clients(service: ClientService = Depends(get_service),
#                       current_user=Depends(require_permission('CLIENT:READ'))) -> list[ClientWithMembersResponse]:
#     return service.list_all()


@client_router.get('/list', response_model=list[ClientWithMembersResponse], status_code=status.HTTP_200_OK)
async def get_clients(service: ClientService = Depends(get_service2)) -> list[ClientWithMembersResponse]:
    return service.list_all()
