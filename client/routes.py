import redis
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_access import get_authorized_database_name
from Building_Master.user.permissions import require_permission
from client.model import ClientResponse, ClientModel, ClientWithMembersResponse
from client.service import ClientService
from Building_Master.connection_access.tenant_database import get_slave_database, get_tenant_session_factory
from utils.redis_client import get_redis

admin_client_router = APIRouter(prefix='/client', tags=['Clients'])

clients_list_adapter = TypeAdapter(list[ClientWithMembersResponse])


def get_service(database: Session = Depends(get_slave_database)) -> ClientService:
    return ClientService(database)


@admin_client_router.post('/create', response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
async def create(model: ClientModel, service: ClientService = Depends(get_service),
                 # current_user=Depends(require_permission('CLIENT:CREATE'))
                 ) -> ClientResponse:
    print('MODELO: ', model)
    return service.create(model)


@admin_client_router.patch('/update/{client_id}', response_model=ClientWithMembersResponse, status_code=status.HTTP_200_OK)
async def update(client_id: int, model: ClientModel, service: ClientService = Depends(get_service),
                 # current_user=Depends(require_permission('CLIENT:UPDATE'))
                 ) -> ClientWithMembersResponse:
    return service.update(client_id, model)


@admin_client_router.get("/list", response_model=list[ClientWithMembersResponse], status_code=status.HTTP_200_OK,)
async def get_clients(
        database_name: str = Depends(get_authorized_database_name),
        cache: Redis = Depends(get_redis),
        # current_user=Depends(require_permission('APARTMENT:READ'))
        ) -> list[ClientWithMembersResponse]:
    cache_key = f"clients:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return clients_list_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = ClientService(db)
        clients_orm = service.list_all()
        clients_response = clients_list_adapter.validate_python(
            clients_orm, from_attributes=True
        )
        serialized = clients_list_adapter.dump_json(
            clients_response
        )
        await cache.set(cache_key, serialized, ex=3600)
        return clients_response
    finally:
        db.close()
