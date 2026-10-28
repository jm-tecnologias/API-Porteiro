from fastapi import APIRouter

from Building_Master.auth.user.employee.routes import user_router
from Building_Master.building.routes import building_router


master_router = APIRouter(prefix="/master")

master_router.include_router(building_router)
master_router.include_router(user_router)



