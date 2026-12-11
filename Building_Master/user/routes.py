import redis
from fastapi import APIRouter, Depends, status
from pydantic import TypeAdapter
from sqlalchemy.orm import Session

from Building_Master.user.model import LoginTokenResponse, UserCreate, UserResponse
from Building_Master.user.service import UserService
from Building_Master.connection_access.master_database import get_master_database
from utils.redis_client import get_redis

user_router = APIRouter(prefix='/user', tags=['Authentication'])

user_data_adapter = TypeAdapter(UserResponse)


def get_service(database: Session = Depends(get_master_database)) -> UserService:
    return UserService(database)


@user_router.post('/login', response_model=LoginTokenResponse, status_code=status.HTTP_200_OK)
async def login(model: UserCreate, service: UserService = Depends(get_service)) -> LoginTokenResponse:
    return service.get_user_login(model.username, model.password)


@user_router.get('/get/{user_id}', response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(user_id: int, service: UserService = Depends(get_service),
                   cache: redis.Redis = Depends(get_redis), ) -> UserResponse:
    # return service.find_by_id(user_id)

    cached_raw = await cache.get(f"user: {user_id}")

    if cached_raw is not None:
        return user_data_adapter.validate_json(cached_raw)

    # 2. Consultar a base de dados
    user_orm = service.find_by_id(user_id)

    # 3. Converter os objectos ORM para modelos Pydantic
    user_response = user_data_adapter.validate_python(
        user_orm,
        from_attributes=True
    )

    # 4. Serializar correctamente, incluindo relações aninhadas
    serialized = user_data_adapter.dump_json(
        user_response
    )

    # 5. Guardar no Redis
    await cache.set(
        f"user: {user_id}",
        serialized,
        ex=86400
    )

    return user_response
