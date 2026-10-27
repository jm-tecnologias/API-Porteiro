
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.auth.dependencies import get_current_user
# from Building_Master.auth.token_dependencies import get_current_user
from Building_Master.database.master_database import get_master_database

from Building_Master.database.schema.user_schema import UserSchema
from Building_Master.database.schema.user_building_schema import UserBuildingsSchema
from Building_Master.database.schema.building_databases_schema import BuildingDatabasesSchema


def get_authorized_database_name(
    master_db: Session = Depends(get_master_database),
    identity= Depends(get_current_user),
) -> str:

    user_id = identity.id

    # 1. Confirmar que o utilizador central existe e está activo.
    user = (
        master_db.query(UserSchema)
        .filter(
            UserSchema.id == user_id,
            UserSchema.is_active.is_(True),
        )
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Utilizador inexistente ou inactivo.",
        )

    # 2. Obter as associações activas.
    associations = (
        master_db.query(UserBuildingsSchema)
        .filter(
            UserBuildingsSchema.user_id == user_id,
            UserBuildingsSchema.is_active.is_(True),
        )
        .all()
    )

    if len(associations) == 0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Utilizador sem edifício associado.",
        )

    if len(associations) > 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Utilizador associado a vários edifícios. "
                   "É necessário seleccionar um contexto autorizado.",
        )

    building_id = associations[0].building_id

    # 3. Obter a configuração operacional do edifício.
    config = (
        master_db.query(BuildingDatabasesSchema)
        .filter(
            BuildingDatabasesSchema.building_id == building_id,
        )
        .first()
    )

    if config is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Configuração da base de dados não encontrada.",
        )

    return config.database_name
