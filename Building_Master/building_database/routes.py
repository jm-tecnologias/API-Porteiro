# --- building_database_router ---
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.building_database.service import BuildingDatabaseService
from Building_Master.connection_access.master_database import get_master_database
from utils.redis_client import get_redis

building_database_router = APIRouter(prefix="/building-database")
building_db_adapter = TypeAdapter(str)


def get_building_db_service(database: Session = Depends(get_master_database)) -> BuildingDatabaseService:
    return BuildingDatabaseService(database)


@building_database_router.get(
    "/get/{database_name}/{user_id}",
    response_model=str,
    status_code=status.HTTP_200_OK,
)
async def get_building_database_config(
    database_name: str,
    user_id: int,
    service: BuildingDatabaseService = Depends(get_building_db_service),
    cache: Redis = Depends(get_redis),
) -> str:
    cache_key = f"building_database:{database_name}:{user_id}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return building_db_adapter.validate_json(cached_raw)

    orm_data = service.find_configs(database_name, user_id)
    response_data = building_db_adapter.validate_python(orm_data, from_attributes=True)
    serialized = building_db_adapter.dump_json(response_data)
    await cache.set(cache_key, serialized, ex=86400)
    return response_data
