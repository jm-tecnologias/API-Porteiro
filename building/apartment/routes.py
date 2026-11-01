from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from building.apartment.model import ApartmentResponse, ApartmentModel
from building.apartment.service import ApartmentService
# from Building_Master.auth.user.permissions import require_permission
from Building_Master.database.tenant_database import get_slave_database

admin_apartment_router = APIRouter(prefix='/apartment', tags=['Apartments'])


def get_service(database: Session = Depends(get_slave_database)) -> ApartmentService:
    return ApartmentService(database)


@admin_apartment_router.post('/create', response_model=ApartmentResponse, status_code=status.HTTP_201_CREATED)
async def register(ap: ApartmentModel, service: ApartmentService = Depends(get_service),
                   # current_user=Depends(require_permission('APARTMENT:CREATE'))
                   ) -> ApartmentResponse:
    return service.create(ap)


@admin_apartment_router.patch('/update/{apartment_id}', response_model=ApartmentResponse,
                              status_code=status.HTTP_201_CREATED)
async def update(apartment_id: int, apartment: ApartmentModel,
                 service: ApartmentService = Depends(get_service),
                 # current_user=Depends(require_permission('APARTMENT:UPDATE'))
                 ) -> ApartmentResponse:
    return service.update(apartment_id, apartment)


@admin_apartment_router.get('/list', response_model=list[ApartmentResponse], status_code=status.HTTP_200_OK)
async def list_all(service: ApartmentService = Depends(get_service),
                   # current_user=Depends(require_permission('APARTMENT:READ'))
                   ) -> list[ApartmentResponse]:
    return service.list_all()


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
