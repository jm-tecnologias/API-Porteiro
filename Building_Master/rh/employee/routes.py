# from fastapi import APIRouter, Depends, status, Query
# from sqlalchemy.orm import Session
#
# from Building_Master.database.master_database import get_master_database
# from Building_Master.rh.employee.model import EmployeeResponse, EmployeeCreate, EmployeeUpdate
# from Building_Master.rh.employee.service import EmployeeService
# # from building.auth.user.employee.permissions import require_permission
#
# employee_router = APIRouter(prefix='/building/rh/employee', tags=['Buildings', 'RH', 'Employees'])
#
#
# def get_service(database: Session = Depends(get_master_database)) -> EmployeeService:
#     return EmployeeService(database)
#
#
# @employee_router.get('/find-all/{building_id}', response_model=list[EmployeeResponse],
#                      status_code=status.HTTP_200_OK)
# async def get(building_id: int, skip: int = Query(default=0, ge=0),
#               limit: int = Query(default=100, ge=1, le=500),
#               service: EmployeeService = Depends(get_service),
#               # current_user=Depends(require_permission('EMPLOYEE:READ'))
#               ) -> list[EmployeeResponse]:
#     return service.find_all(building_id, skip, limit)
#
#
# @employee_router.post('/register', response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
# async def create(employee: EmployeeCreate, service: EmployeeService = Depends(get_service),
#                  # current_user=Depends(require_permission('EMPLOYEE:CREATE'))
#                  ) -> EmployeeResponse:
#     return service.create(employee)
#
#
# @employee_router.patch('/update/{employee_id}', response_model=EmployeeResponse,
#                        status_code=status.HTTP_201_CREATED)
# async def update(employee_id: int, employee: EmployeeUpdate,
#                  service: EmployeeService = Depends(get_service),
#                  # current_user=Depends(require_permission('EMPLOYEE:UPDATE'))
#                  ) -> EmployeeResponse:
#     return service.update(employee_id, employee)
