from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from requests import Session

from Building_Master.connection_access.tenant_database import get_slave_database
from park.residential.vehicle_parking_space.model import VehicleParkingSpaceResponse, VehicleParkingSpaceCreate
from park.residential.vehicle_parking_space.service import VehicleParkingSpaceService

vehicle_parking_space_router = APIRouter(prefix='/residential/park/parking', tags=['Parks'])

vehicle_parking_space_adapter = TypeAdapter(list[VehicleParkingSpaceResponse])


def get_service(database: Session = Depends(get_slave_database)) -> VehicleParkingSpaceService:
    return VehicleParkingSpaceService(database)


@vehicle_parking_space_router.post('/create', response_model=VehicleParkingSpaceResponse,
                                   status_code=status.HTTP_201_CREATED)
async def create(model: VehicleParkingSpaceCreate,
                 service: VehicleParkingSpaceService = Depends(get_service)) -> VehicleParkingSpaceResponse:
    return service.create(model)
