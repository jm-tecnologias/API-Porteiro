from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.database.tenant_database import get_slave_database
from building.category.model import CategoryResponse
from building.category.service import CategoryService

admin_category_router = APIRouter(prefix='/category', tags=['Categories'])


def get_service(database: Session = Depends(get_slave_database)) -> CategoryService:
    return CategoryService(database)


@admin_category_router.get('/get/{category_id}', response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def list_categories(category_id: int, service: CategoryService = Depends(get_service),
                          # current_user=Depends(require_permission('APARTMENT:READ'))
                          ) -> CategoryResponse:
    return service.find_by_id(category_id)


@admin_category_router.get('/list', response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def list_categories(service: CategoryService = Depends(get_service),
                          # current_user=Depends(require_permission('APARTMENT:READ'))
                          ) -> list[CategoryResponse]:
    return service.list_all()
