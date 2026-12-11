import redis
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.building.model import BuildingResponse, BuildingCreate, BuildingUpdate
from Building_Master.building.service import BuildingService
from Building_Master.connection_access.master_database import get_master_database
from utils.redis_client import get_redis
from pydantic import TypeAdapter
# from building.auth.user.employee.permissions import require_permission
from redis.asyncio import Redis

building_router = APIRouter(prefix='/building', tags=['Buildings'])
building_data_adapter = TypeAdapter(BuildingResponse)


def get_build_service(database: Session = Depends(get_master_database)) -> BuildingService:
    return BuildingService(database)


# @building_router.post('/register', response_model=BuildingResponse, status_code=status.HTTP_201_CREATED)
# async def create(build: BuildingCreate, service: BuildingService = Depends(get_build_service),
#                  # current_user=Depends(require_permission('BUILDING:CREATE'))
#                  ) -> BuildingResponse:
#     return service.create(build)
#
#
# @building_router.patch('/update/{build_id}', response_model=BuildingResponse, status_code=status.HTTP_201_CREATED)
# async def update(build_id: int, build: BuildingUpdate,
#                  service: BuildingService = Depends(get_build_service),
#                  # current_user=Depends(require_permission('BUILDING:UPDATE'))
#                  ) -> BuildingResponse:
#     return service.update(build_id=build_id, build_data=build)
#
#
# @building_router.get('/list-all', response_model=list[BuildingResponse], status_code=status.HTTP_200_OK)
# async def list_buildings(service: BuildingService = Depends(get_build_service),
#                          # current_user=Depends(require_permission('BUILDING:READ'))
#                          ) -> list[BuildingResponse]:
#     return service.find_all_buildings()


@building_router.get(
    "/get/{building_id}",
    response_model=BuildingResponse,
    status_code=status.HTTP_200_OK,
)
async def get_building(
    building_id: int,
    service: BuildingService = Depends(get_build_service),
    cache: Redis = Depends(get_redis),
) -> BuildingResponse:
    cache_key = f"building:{building_id}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return building_data_adapter.validate_json(cached_raw)

    building_orm = service.get_building(building_id)
    building_response = building_data_adapter.validate_python(building_orm, from_attributes=True)
    serialized = building_data_adapter.dump_json(building_response)
    await cache.set(cache_key, serialized, ex=86400)
    return building_response

