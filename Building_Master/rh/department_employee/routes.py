# from fastapi import APIRouter, Depends, status
# from sqlalchemy.orm import Session
#
# from Building_Master.database.master_database import get_master_database
# from Building_Master.rh.department_employee.model import DepartmentEmployeeResponse, DepartmentEmployeeCreate, \
#     DepartmentEmployeeUpdate
# from Building_Master.rh.department_employee.service import DepartmentEmployeeService
#
# DepartmentEmployee_router = APIRouter(prefix='/building/rh/employee-in-department', tags=['Buildings', 'RH', 'Employees', 'Departments'])
#
#
# def get_service(database: Session = Depends(get_master_database)) -> DepartmentEmployeeService:
#     return DepartmentEmployeeService(database)
#
#
# @DepartmentEmployee_router.get('/list-all', response_model=list[DepartmentEmployeeResponse], status_code=status.HTTP_200_OK)
# async def list_all(service: DepartmentEmployeeService = Depends(get_service)) -> list[DepartmentEmployeeResponse]:
#     return service.list_all()
#
#
# @DepartmentEmployee_router.post('/register', response_model=DepartmentEmployeeResponse, status_code=status.HTTP_201_CREATED)
# async def create(depemp_data: DepartmentEmployeeCreate, service: DepartmentEmployeeService = Depends(get_service)) -> DepartmentEmployeeResponse:
#     return service.create(depemp_data)
#
#
# @DepartmentEmployee_router.patch('/update', response_model=DepartmentEmployeeResponse, status_code=status.HTTP_201_CREATED)
# async def update(old_data: DepartmentEmployeeResponse, new_data: DepartmentEmployeeUpdate,
#                  service: DepartmentEmployeeService = Depends(get_service)) -> DepartmentEmployeeResponse:
#     return service.update(old_data, new_data)
