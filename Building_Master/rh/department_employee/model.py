# from typing import Optional
# from datetime import date, datetime
# from pydantic import BaseModel, ConfigDict, Field
# # ============================================================
# # CONFIGURAÇÃO BASE
# # ============================================================
#
#
# class SchemaBase(BaseModel):
#     model_config = ConfigDict(from_attributes=True)
#
#
# # ============================================================
# # DEPARTMENT_EMPLOYEE
# # ============================================================
#
# class DepartmentEmployeeCreate(SchemaBase):
#     department_id: Optional[int] = None
#     employee_id: Optional[int] = None
#     position: Optional[str] = None
#     initial_date: Optional[date] = None
#     final_date: Optional[date] = None
#     description: Optional[str] = None
#     is_active: Optional[bool] = True
#
#
# class DepartmentEmployeeUpdate(SchemaBase):
#     position: Optional[str] = None
#     initial_date: Optional[date] = None
#     final_date: Optional[date] = None
#     description: Optional[str] = None
#     is_active: Optional[bool] = True
#
#
# class DepartmentEmployeeResponse(SchemaBase):
#     department_id: int
#     employee_id: int
#     position: str
#     initial_date: date
#     final_date: date | None
#     description: str | None
#     is_active: bool
#     created_at: datetime
#     updated_at: datetime
