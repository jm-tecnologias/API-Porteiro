from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.auth.dependencies import get_current_user
from Building_Master.database.master_database import get_master_database

from Building_Master.database.schema.user_schema import UserSchema
from Building_Master.database.schema.user_building_schema import (
    UserBuildingsSchema,
)
from Building_Master.database.schema.building_databases_schema import (
    BuildingDatabasesSchema,
)


def get_authorized_database_name(
        database_name: str,
        master_db: Session = Depends(get_master_database),
        identity=Depends(get_current_user),
) -> str:
    user_id = identity.id

    # 1. Confirmar que o utilizador existe e está activo.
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
        ).all()
    )

    if len(associations) == 0:
        HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Utilizador sem edifício associado.")

    if len(associations) > 2:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Utilizador associado a vários edifícios. É necessário seleccionar um contexto autorizado.")

    if associations is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Não tem autorização para aceder a este edifício.",
        )

    # 4. Obter a configuração activa da base de dados.
    configs = (
        master_db.query(
            BuildingDatabasesSchema,
            UserBuildingsSchema)
        .filter(
            BuildingDatabasesSchema.database_name.like(f"{database_name}%"),
            BuildingDatabasesSchema.is_active.is_(True),
            BuildingDatabasesSchema.building_id == UserBuildingsSchema.building_id,
            UserBuildingsSchema.user_id == user_id,
        )
        .first()
    )

    if configs is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Configuração da base de dados não encontrada; Serviço/acesso indisponivel/restringido!")

    if len(configs) > 2:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Existe mais de uma base de dados activa para este edifício.",
        )



    return configs[0].database_name

