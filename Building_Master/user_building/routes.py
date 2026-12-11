# --- users_building_router ---
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.master_database import get_master_database
from Building_Master.user_building.model import UserBuildingResponse
from Building_Master.user_building.service import UserBuildingService
from utils.redis_client import get_redis

users_building_router = APIRouter(prefix="/users-building")
users_building_adapter = TypeAdapter(list[UserBuildingResponse])


def get_user_building_service(database: Session = Depends(get_master_database)) -> UserBuildingService:
    return UserBuildingService(database)


@users_building_router.get(
    "/get/{user_id}",
    response_model=list[UserBuildingResponse],
    status_code=status.HTTP_200_OK,
)
async def get_user_associations(
    user_id: int,
    service: UserBuildingService = Depends(get_user_building_service),
    cache: Redis = Depends(get_redis),
) -> list[UserBuildingResponse]:
    cache_key = f"users_building:{user_id}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return users_building_adapter.validate_json(cached_raw)

    orm_data = service.list_associations(user_id)
    response_data = users_building_adapter.validate_python(orm_data, from_attributes=True)
    serialized = users_building_adapter.dump_json(response_data)
    await cache.set(cache_key, serialized, ex=86400)
    return response_data