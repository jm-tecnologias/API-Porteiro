from fastapi import APIRouter

from Building_Master.user.routes import user_router
from Building_Master.building.routes import building_router
from Building_Master.building_database.routes import building_database_router
from Building_Master.user_building.routes import users_building_router

master_router = APIRouter(prefix="/master")

master_router.include_router(building_router)
master_router.include_router(user_router)
master_router.include_router(users_building_router)
master_router.include_router(building_database_router)



