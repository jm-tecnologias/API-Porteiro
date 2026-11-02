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
# # ============================================================
# # EMPLOYEE
# # ============================================================
#
#
# class EmployeeCreate(SchemaBase):
#     code: Optional[str] = None
#     name: Optional[str] = None
#     surname: Optional[str] = None
#     description: Optional[str] = None
#     building_id: Optional[int] = None
#     is_active: Optional[bool] = True
#
#
# class EmployeeUpdate(SchemaBase):
#     code: Optional[str] = None
#     name: Optional[str] = None
#     surname: Optional[str] = None
#     description: Optional[str] = None
#     building_id: Optional[int] = None
#     is_active: Optional[bool] = True
#
#
# class EmployeeResponse(SchemaBase):
#     id: int
#     code: str
#     name: str
#     surname: str
#     description: str | None
#     building_id: int
#     is_active: bool
#     created_at: datetime
#     updated_at: datetime
