# from contextlib import asynccontextmanager
# from fastapi import FastAPI
# from starlette.middleware.cors import CORSMiddleware

from fastapi import APIRouter

from Building_Master.building.routes import building_router


master_router = APIRouter(prefix="/master")

master_router.include_router(building_router)



