from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from Building_Master.building.contact.model import ContactResponse, ContactCreate, ContactUpdate
from Building_Master.building.contact.service import ContactService
from Building_Master.connection_access.master_database import get_master_database

# from building.auth.user.employee.permissions import require_permission

contact_router = APIRouter(prefix='/building/contact', tags=['Buildings', 'Contacts'])


def get_contact_service(database: Session = Depends(get_master_database)) -> ContactService:
    return ContactService(database)


@contact_router.get('/find-all/{build_id}', response_model=list[ContactResponse],
                    status_code=status.HTTP_200_OK)
async def get_all(build_id: int,
                  skip: int = Query(default=0, ge=0),
                  limit: int = Query(default=100, ge=1, le=500),
                  service: ContactService = Depends(get_contact_service),
                  # current_user=Depends(require_permission('CONTACT:READ'))
                  ) -> list[ContactResponse]:
    return service.find_all(building_id=build_id, skip=skip, limit=limit)


@contact_router.post('/register', response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
async def create(contact: ContactCreate, service: ContactService = Depends(get_contact_service),
                 # current_user=Depends(require_permission('CONTACT:CREATE'))
                 ) -> ContactResponse:
    return service.create(contact)


@contact_router.patch('/update/{contact_id}', response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
async def update(contact_id: int, contact: ContactUpdate,
                 service: ContactService = Depends(get_contact_service),
                 # current_user=Depends(require_permission('CONTACT:UPDATE'))
                 ) -> ContactResponse:
    return service.update(contact_id=contact_id, contact_data=contact)
