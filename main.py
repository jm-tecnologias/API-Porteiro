from park.main import residential_park_router
from utils.config import settings
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware

from Building_Master.connection_access.master_database import create_database_tables
from Building_Master.main import master_router
from building.main import building_router
from client.main import client_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # get_master_database()
    create_database_tables()
    yield


app = FastAPI(title="Building-Management",
              version="1.0.0",
              lifespan=lifespan,
              debug=settings.DEBUG,
              docs_url="/docs" if settings.IS_DEVELOPMENT else None,
              redoc_url="/redoc" if settings.IS_DEVELOPMENT else None,
              openapi_url="/openapi.json" if settings.IS_DEVELOPMENT else None
              )

# para disponivilizar as imagens de codigo de barras
app.mount('/media',
          StaticFiles(directory='media'), name='media')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"Message": "Gate Control API System Is Online."}


# Rotas Administrativas
app.include_router(master_router)
app.include_router(client_router)
app.include_router(building_router)
app.include_router(residential_park_router)
