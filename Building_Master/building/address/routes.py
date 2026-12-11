from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from Building_Master.building.address.model import AddressResponse, AddressCreate, AddressUpdate
from Building_Master.building.address.service import AddressService
from Building_Master.connection_access.master_database import get_master_database

# from building.auth.user.employee.permissions import require_permission

address_router = APIRouter(prefix='/building/address', tags=['Buildings', 'Address'])


def get_service(database: Session = Depends(get_master_database)) -> AddressService:
    return AddressService(database)


@address_router.get('/get/{building_id}', response_model=AddressResponse,
                    status_code=status.HTTP_200_OK)
async def get(building_id: int, service: AddressService = Depends(get_service),
              # current_user=Depends(require_permission('ADDRESS:READ'))
              ) -> AddressResponse:
    return service.find_building_address(building_id)


@address_router.post('/register', response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def create(address_data: AddressCreate, service: AddressService = Depends(get_service),
                 # current_user=Depends(require_permission('ADDRESS:CREATE'))
                 ) -> AddressResponse:
    return service.create(address_data)


@address_router.patch('/update/{address_id}', response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def update(address_id: int, address_data: AddressUpdate,
                 service: AddressService = Depends(get_service),
                 # current_user=Depends(require_permission('ADDRESS:UPDATE'))
                 ) -> AddressResponse:
    return service.update(address_id=address_id, address_data=address_data)
