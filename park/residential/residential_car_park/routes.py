from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_database import get_slave_database, get_authorized_database_name, \
    get_tenant_session_factory
from park.residential.residential_car_park.model import ResidentialCarParkResponse, ResidentialCarParkCreate
from park.residential.residential_car_park.service import ResidentialCarParkService
from utils.redis_client import get_redis

residential_car_park_router = APIRouter(prefix='/residential/park', tags=['Parks'])

residential_car_park_adapter = TypeAdapter(list[ResidentialCarParkResponse])


def get_service(database: Session = Depends(get_slave_database)) -> ResidentialCarParkService:
    return ResidentialCarParkService(database)


@residential_car_park_router.post('/create', response_model=ResidentialCarParkResponse,
                                  status_code=status.HTTP_201_CREATED)
async def create_park(model: ResidentialCarParkCreate,
                      service: ResidentialCarParkService = Depends(get_service)) -> ResidentialCarParkResponse:
    return service.create(model)


@residential_car_park_router.get('/get/{building_id}', response_model=ResidentialCarParkResponse,
                                 status_code=status.HTTP_200_OK)
async def get_park(building_id: int,
                   service: ResidentialCarParkService = Depends(get_service)) -> ResidentialCarParkResponse:
    return service.get_park_by_building_id(building_id)


@residential_car_park_router.get('/list', response_model=list[ResidentialCarParkResponse],
                                 status_code=status.HTTP_200_OK)
async def list_parks(
        database_name: str = Depends(get_authorized_database_name),
        cache: Redis = Depends(get_redis),
        # current_user=Depends(require_permission('APARTMENT:READ'))
) -> list[ResidentialCarParkResponse]:
    cache_key = f"residential_park:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return residential_car_park_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = ResidentialCarParkService(db)
        park_orm = service.list_all()
        park_response = residential_car_park_adapter.validate_python(
            park_orm, from_attributes=True
        )
        serialized = residential_car_park_adapter.dump_json(
            park_response
        )
        await cache.set(cache_key, serialized, ex=3600)
        return park_response
    finally:
        db.close()
