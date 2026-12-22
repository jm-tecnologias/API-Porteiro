from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_database import get_slave_database
from park.residential.residential_parking_space.model import ResidentialParkingSpaceResponse, \
    ResidentialParkingSpaceCreate
from park.residential.residential_parking_space.service import ResidentialParkingSpaceService

residential_parking_space_router = APIRouter(prefix='/residential/park/space', tags=['Parks'])

residential_parking_space_adapter = TypeAdapter(list[ResidentialParkingSpaceResponse])


def get_service(database: Session = Depends(get_slave_database)) -> ResidentialParkingSpaceService:
    return ResidentialParkingSpaceService(database)


@residential_parking_space_router.post('/create', response_model=ResidentialParkingSpaceResponse,
                                       status_code=status.HTTP_201_CREATED)
async def create(model: ResidentialParkingSpaceCreate,
                 service: ResidentialParkingSpaceService = Depends(get_service)) -> ResidentialParkingSpaceResponse:
    return service.create(model)


@residential_parking_space_router.get('/get/{park_id}', response_model=list[ResidentialParkingSpaceResponse],
                                      status_code=status.HTTP_200_OK)
async def get_park_spaces(park_id: int,
                          service: ResidentialParkingSpaceService
                          = Depends(get_service)) -> list[ResidentialParkingSpaceResponse]:
    return service.list_all_park_spaces(park_id)
