import redis
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_access import get_authorized_database_name
from Building_Master.connection_access.tenant_database import get_slave_database, get_tenant_session_factory
from building.category.model import CategoryResponse
from building.category.service import CategoryService
from utils.redis_client import get_redis

admin_category_router = APIRouter(prefix='/category', tags=['Categories'])

CATEGORY_LIST_CACHE_KEY = 'categories'
CACHE_TTL_SECONDS = 3600
categories_list_adapter = TypeAdapter(list[CategoryResponse])


def get_service(database: Session = Depends(get_slave_database)) -> CategoryService:
    return CategoryService(database)


@admin_category_router.get('/get/{category_id}', response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def list_categories(category_id: int, service: CategoryService = Depends(get_service),
                          # current_user=Depends(require_permission('APARTMENT:READ'))
                          ) -> CategoryResponse:
    return service.find_by_id(category_id)


@admin_category_router.get('/list', response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def list_categories(
        database_name: str = Depends(get_authorized_database_name),
        cache: Redis = Depends(get_redis),
        # current_user=Depends(require_permission('APARTMENT:READ'))
) -> list[CategoryResponse]:
    cache_key = f"categories:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return categories_list_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = CategoryService(db)
        categories_orm = service.list_all()
        categories_response = categories_list_adapter.validate_python(
            categories_orm, from_attributes=True
        )
        serialized = categories_list_adapter.dump_json(categories_response)
        await cache.set(cache_key, serialized, ex=CACHE_TTL_SECONDS)
        return categories_response
    finally:
        db.close()
