# from contextlib import asynccontextmanager
# from fastapi import FastAPI
# from starlette.middleware.cors import CORSMiddleware
#
# from Building_Master.auth.user.employee.routes import teste_user_router
# from Building_Master.database.master_database import get_master_database, create_database_tables
# from Building_Master.routes import building_router


# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # get_master_database()
#     create_database_tables()
#     yield
#
#
# app = FastAPI(title="Building-Master", version="1.0.0", lifespan=lifespan)
#
# # para disponivilizar as imagens de codigo de barras
#
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
#
# @app.get("/")
# def root():
#     return {"Hello": "World"}
#
#
# # Rotas Administrativas
# app.include_router(building_router)
# app.include_router(teste_user_router)
from fastapi import APIRouter

from Building_Master.building.routes import building_router
from Building_Master.database.tenant_database import get_slave_database


router = APIRouter(prefix="/master")

router.include_router(building_router)


def initialize_database():
    get_slave_database()
