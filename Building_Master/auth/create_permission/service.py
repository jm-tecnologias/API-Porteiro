from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from Building_Master.auth.create_permission.dao import PermissionDAO
from Building_Master.auth.create_permission.model import PermissionModel, PermissionResponse
from Building_Master.database.schema.permission_schema import PermissionSchema


class PermissionService:
    def __init__(self, database: Session):
        self.dao = PermissionDAO(database)

    def create(self, model: PermissionModel) -> PermissionResponse:
        permission = self.dao.check_permission(model.module, model.action)
        if permission:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Permission already Exist!')
        new = PermissionSchema(
            module=model.module,
            action=model.action,
            code=str(model.module+":"+model.action)
        )
        try:
            return self.dao.create(new)
        except SQLAlchemyError:
            self.dao.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Was Not Possible To Add Data!')

    def has_permission(self, user_id: int, permission_code: str) -> bool:
        if self.dao.has_permission(user_id, permission_code):
            return True
        else:
            return False

# from utils.database import SessionLocal
# from building.database import models
# database = SessionLocal()
# try:
#     service = PermissionService(database)
#     data = PermissionModel(
#         module="CONTACT",
#         action="CREATE",
#     )
#     user = service.create(data)
#     # print(service.has_permission(1, 'VISITOR_CHECK_IN_OUT:CREATE'))
# finally:
#     database.close()
