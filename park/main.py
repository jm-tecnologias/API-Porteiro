from fastapi import APIRouter

from park.residential.residential_car_park.routes import residential_car_park_router

residential_park_router = APIRouter(prefix='/api')

residential_park_router.include_router(residential_car_park_router)
