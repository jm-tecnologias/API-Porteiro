from fastapi import Depends, HTTPException, status
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.building_database.service import BuildingDatabaseService
from Building_Master.connection_access.dependencies import get_current_user
from Building_Master.connection_access.master_database import MasterSessionLocal
from Building_Master.user.service import UserService  # ajuste o import se necessário
from Building_Master.user_building.service import UserBuildingService
from utils.redis_client import get_redis

AUTH_DB_CACHE_TTL = 60  # segundos (curto para refletir revogações de acesso rápido)


async def get_authorized_database_name(
    database_name: str,
    identity=Depends(get_current_user),
    cache: Redis = Depends(get_redis),
) -> str:
    user_id = identity.id
    cache_key = f"auth_db:{user_id}:{database_name}"

    cached_db_name = await cache.get(cache_key)
    if cached_db_name is not None:
        if isinstance(cached_db_name, bytes):
            cached_db_name = cached_db_name.decode("utf-8")
        if not cached_db_name:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Acesso negado à base de dados do condomínio.",
            )
        return cached_db_name

    # Só abre sessão na master_database em caso de cache miss
    db: Session = MasterSessionLocal()
    try:
        user_service = UserService(db)
        assoc_service = UserBuildingService(db)
        db_config_service = BuildingDatabaseService(db)

        user = user_service.find_by_id(user_id)
        if not user or not getattr(user, "is_active", True):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Utilizador inativo ou inexistente.",
            )

        associations = assoc_service.list_associations(user_id)
        if not associations:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Utilizador sem associações ativas.",
            )

        config = db_config_service.find_configs(database_name, user_id)
        resolved_name = config.database_name if hasattr(config, "database_name") else str(config).strip('"')

        if not resolved_name:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Configuração de base de dados inválida.",
            )

        await cache.set(cache_key, resolved_name, ex=AUTH_DB_CACHE_TTL)
        return resolved_name
    finally:
        db.close()
