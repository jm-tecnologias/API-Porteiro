
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.auth.create_permission.service import PermissionService
from Building_Master.connection_access.dependencies import get_current_user
from Building_Master.connection_access.master_database import get_master_database
from Building_Master.connection_access.tenant_database import get_slave_database


def require_permission(permission_code: str):
    def dependency(
        current_user=Depends(get_current_user),
        database: Session = Depends(get_master_database),
    ):
        permission_service = PermissionService(database)

        has_permission = permission_service.has_permission(
            user_id=current_user.id,
            permission_code=permission_code,
        )

        if not has_permission:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Não tens permissão para executar esta operação.",
            )

        return current_user

    return dependency
