from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from Building_Master.rh.department.model import DepartmentResponse, DepartmentCreate, DepartmentUpdate
from Building_Master.rh.department.service import DepartmentService
from building.auth.user.employee.permissions import require_permission
from building.database.database import get_database

department_router = APIRouter(prefix='/building/rh/department', tags=['Buildings', 'RH', 'Departments'])


def get_service(database: Session = Depends(get_database)) -> DepartmentService:
    return DepartmentService(database)


@department_router.get('/find-all/{building_id}/{state}', response_model=list[DepartmentResponse],
                       status_code=status.HTTP_200_OK)
async def get(building_id: int, state: bool = None,
              skip: int = Query(default=0, ge=0),
              limit: int = Query(default=100, ge=1, le=500),
              service: DepartmentService = Depends(get_service),
              current_user=Depends(require_permission('DEPARTMENT:READ'))) -> list[DepartmentResponse]:
    return service.find_all(building_id=building_id, state=state, skip=skip, limit=limit)


@department_router.post('/register', response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
async def create(department: DepartmentCreate, service: DepartmentService = Depends(get_service),
                 current_user=Depends(require_permission('DEPARTMENT:CREATE'))) -> DepartmentResponse:
    return service.create(department)


@department_router.patch('/update/{dep_id}', response_model=DepartmentResponse,
                         status_code=status.HTTP_201_CREATED)
async def update(dep_id: int, department: DepartmentUpdate,
                 service: DepartmentService = Depends(get_service),
                 current_user=Depends(require_permission('DEPARTMENT:UPDATE'))) -> DepartmentResponse:
    return service.update(dep_id, department)
