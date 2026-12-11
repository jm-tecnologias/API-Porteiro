from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_access import get_authorized_database_name
# from building.auth.user.employee.permissions import require_permission
from client.member.visitor.model import VisitorResponse, VisitorModel
from client.member.visitor.service import VisitorService
from Building_Master.connection_access.tenant_database import get_slave_database, get_tenant_session_factory
from utils.redis_client import get_redis

admin_visitor_router = APIRouter(prefix='/visitor', tags=['Visitors'])

VISITORS_LIST_CACHE_KEY = 'visitors'
CACHE_TTL_SECONDS = 3600
visitors_list_adapter = TypeAdapter(list[VisitorResponse])


def get_service(database: Session = Depends(get_slave_database)) -> VisitorService:
    return VisitorService(database)


@admin_visitor_router.post('/create', response_model=VisitorResponse, status_code=status.HTTP_200_OK)
async def create(model: VisitorModel, service: VisitorService = Depends(get_service)) -> VisitorResponse:
    return service.create(model)


@admin_visitor_router.patch('/update/{visitor_id}', response_model=VisitorResponse, status_code=status.HTTP_200_OK)
async def invite_cancellation(visitor_id: int, model: VisitorModel, service: VisitorService = Depends(get_service),
                              # current_user=Depends(require_permission('MEMBER:UPDATE'))
                              ) -> VisitorResponse:
    return service.invite_cancellation(visitor_id, model)


# ==============================
# scan visitor for portaria
# ==============================
@admin_visitor_router.get('/scan/{token}', response_model=VisitorResponse,
                          status_code=status.HTTP_200_OK)
async def get_visitor(token: str,
                      service: VisitorService = Depends(get_service),
                      # current_user=Depends(require_permission('VISITOR:READ'))
                      ) -> VisitorResponse:
    return service.scan_visitor(token)


@admin_visitor_router.get('/list', response_model=list[VisitorResponse], status_code=status.HTTP_200_OK)
async def list_all_visitors(
        database_name: str = Depends(get_authorized_database_name),
        cache: Redis = Depends(get_redis)
        # current_user=Depends(require_permission('VISITOR:READ'))
         ) -> list[VisitorResponse]:
    cache_key = f"visitors:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return visitors_list_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = VisitorService(db)
        visitors_orm = service.list_all()
        visitors_response = visitors_list_adapter.validate_python(
            visitors_orm, from_attributes=True
        )
        serialized = visitors_list_adapter.dump_json(visitors_response)
        await cache.set(cache_key, serialized, ex=CACHE_TTL_SECONDS)
        return visitors_response
    finally:
        db.close()
