from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware

from Building_Master.auth.user.employee.routes import teste_user_router
# from Building_Master.building.address.routes import address_router
# from Building_Master.building.contact.routes import contact_router
# # from Building_Master.database.master_database import get_master_database
# from Building_Master.rh.department.routes import department_router
# from Building_Master.rh.department_employee.routes import DepartmentEmployee_router
# from Building_Master.rh.employee.routes import employee_router
# from building.apartment.routes import apartment_router
# from building.check_in_out.member.routes import admin_member_checkInOut_router
# from building.check_in_out.visitor.routes import admin_visitor_checkInOut_router

from Building_Master.database.master_database import create_database_tables
from Building_Master.main import master_router
from client.main import router as client_router
from building.main import building_router

# from building.occupational_historic.routes import historic_router
#
# from building.routes import building_router
# from client.member.routes import admin_member_router
# from client.member.visitor.routes import admin_visitor_router
# from client.main import router as client_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_database_tables()
    # get_master_database()
    yield


app = FastAPI(title="Building-Management", version="1.0.0", lifespan=lifespan)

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
    return {"Hello": "World"}


# Rotas Administrativas

# app.include_router(contact_router)
# app.include_router(address_router)
# app.include_router(department_router)
# app.include_router(employee_router)
# app.include_router(DepartmentEmployee_router)
# app.include_router(apartment_router)
# # app.include_router(employee_user_router)
# # app.include_router(client_router)
# app.include_router(admin_member_router)
# app.include_router(admin_member_checkInOut_router)
# app.include_router(admin_visitor_router)
# app.include_router(admin_visitor_checkInOut_router)
# app.include_router(historic_router)
#
# # Rotas para aplicacao mobile do cliente
# # app.include_router(client_user_router)
# # app.include_router(admin_member_router)
# # app.include_router(visitor_router)
# # app.include_router(user_router)
# # app.include_router(member_router)
# # app.include_router(visitor_router)
#
#
app.include_router(master_router)

app.include_router(teste_user_router)
app.include_router(client_router)
app.include_router(building_router)
