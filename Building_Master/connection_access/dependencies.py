from types import SimpleNamespace
import json
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from redis.asyncio import Redis

from Building_Master.connection_access.master_database import MasterSessionLocal
from Building_Master.user.dao import UserDAO
from utils.auth_service import AuthService
from utils.redis_client import get_redis

security = HTTPBearer(auto_error=True)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    cache: Redis = Depends(get_redis),
):
    user_id = AuthService.decode_token_user_id(credentials.credentials, expected_type="access")
    cache_key = f"auth_user:{user_id}"

    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        if isinstance(cached_raw, bytes):
            cached_raw = cached_raw.decode("utf-8")
        user_data = json.loads(cached_raw)
        if not user_data.get("is_active", False):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Utilizador desactivado.",
            )
        return SimpleNamespace(**user_data)

    db = MasterSessionLocal()
    try:
        auth_service = AuthService(database=db, dao_class=UserDAO)
        user = auth_service.verify_token(credentials.credentials, expected_type="access")

        payload = {
            "id": user.id,
            "is_active": bool(getattr(user, "is_active", True)),
            "email": getattr(user, "email", None),
            "role": getattr(user, "role", getattr(user, "user_type", None)),
        }
        await cache.set(cache_key, json.dumps(payload), ex=120)
        return user
    finally:
        db.close()