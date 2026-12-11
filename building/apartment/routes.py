from Building_Master.connection_access.tenant_access import get_authorized_database_name
from Building_Master.connection_access.tenant_database import get_tenant_session_factory

from redis.asyncio import Redis
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from sqlalchemy.orm import Session

from building.apartment.model import ApartmentResponse, ApartmentModel
from building.apartment.service import ApartmentService
from Building_Master.user.permissions import require_permission
from Building_Master.connection_access.tenant_database import get_slave_database
from utils.redis_client import get_redis

admin_apartment_router = APIRouter(prefix='/apartment', tags=['Apartments'])

CACHE_TTL_SECONDS = 3600
apartments_list_adapter = TypeAdapter(list[ApartmentResponse])


def get_service(database: Session = Depends(get_slave_database)) -> ApartmentService:
    return ApartmentService(database)


@admin_apartment_router.post('/create', response_model=ApartmentResponse, status_code=status.HTTP_201_CREATED)
async def register(ap: ApartmentModel, service: ApartmentService = Depends(get_service),
                   current_user=Depends(require_permission('APARTMENT:CREATE'))
                   ) -> ApartmentResponse:
    return service.create(ap)


@admin_apartment_router.patch('/update/{apartment_id}', response_model=ApartmentResponse,
                              status_code=status.HTTP_201_CREATED)
async def update(apartment_id: int, apartment: ApartmentModel,
                 service: ApartmentService = Depends(get_service),
                 # current_user=Depends(require_permission('APARTMENT:UPDATE'))
                 ) -> ApartmentResponse:
    return service.update(apartment_id, apartment)


@admin_apartment_router.get(
    "/list",
    response_model=list[ApartmentResponse],
    status_code=status.HTTP_200_OK,
)
async def list_all(
    database_name: str = Depends(get_authorized_database_name),
    cache: Redis = Depends(get_redis),
) -> list[ApartmentResponse]:
    cache_key = f"apartments:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return apartments_list_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = ApartmentService(db)
        apartment_orm = service.list_all()
        apartment_response = apartments_list_adapter.validate_python(
            apartment_orm, from_attributes=True
        )
        serialized = apartments_list_adapter.dump_json(apartment_response)
        await cache.set(cache_key, serialized, ex=CACHE_TTL_SECONDS)
        return apartment_response
    finally:
        db.close()


@admin_apartment_router.get('/get-client-apartment/{client_id}', response_model=ApartmentResponse,
                            status_code=status.HTTP_200_OK)
async def get_apartment(client_id: int, service: ApartmentService = Depends(get_service),
                        # current_user=Depends(require_permission('APARTMENT:READ'))
                        ) -> ApartmentResponse:
    return service.get_apartment_by_client_id(client_id)


# ==============================
# get apartment for portaria
# ==============================
@admin_apartment_router.get('/get-apartment/{apartment_id}', response_model=ApartmentResponse,
                            status_code=status.HTTP_200_OK)
async def get_apartment(apartment_id: int, service: ApartmentService = Depends(get_service),
                        # current_user=Depends(require_permission('APARTMENT:READ'))
                        ) -> ApartmentResponse:
    return service.get_apartment_by_id(apartment_id)
