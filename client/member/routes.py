import redis
from fastapi import APIRouter, Depends, status, Request, UploadFile, File, HTTPException, Header
from pydantic import TypeAdapter
from redis.asyncio import Redis
from sqlalchemy.orm import Session

from Building_Master.connection_access.tenant_access import get_authorized_database_name
# from building.auth.user.employee.permissions import require_permission
from client.member.model import MemberResponse, MemberModel
from client.member.service import MemberService
from Building_Master.connection_access.tenant_database import get_slave_database, get_tenant_session_factory
# ==================================
from pathlib import Path
from uuid import uuid4
from utils.apiConfig import API_CONFIG
from utils.redis_client import get_redis

# ==================================

admin_member_router = APIRouter(prefix='/member', tags=['Members'])

MEMBERS_LIST_CACHE_KEY = 'members'
CACHE_TTL_SECONDS = 3600
members_list_adapter = TypeAdapter(list[MemberResponse])


def get_service(database: Session = Depends(get_slave_database)) -> MemberService:
    return MemberService(database)


@admin_member_router.post('/create', response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
async def create(model: MemberModel, service: MemberService = Depends(get_service),
                 # current_user=Depends(require_permission('MEMBER:CREATE'))
                 ) -> MemberResponse:
    return service.create(model)


@admin_member_router.patch('/update/{member_id}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def update(member_id: int, model: MemberModel, service: MemberService = Depends(get_service),
                 # current_user=Depends(require_permission('MEMBER:UPDATE'))
                 ) -> MemberResponse:
    return service.update(member_id, model)


@admin_member_router.get('/list', response_model=list[MemberResponse], status_code=status.HTTP_200_OK)
async def list_all_members(
        database_name: str = Depends(get_authorized_database_name),
        cache: Redis = Depends(get_redis)
        # current_user=Depends(require_permission('MEMBER:READ'))
        ) -> list[MemberResponse]:
    cache_key = f"members:{database_name}"
    cached_raw = await cache.get(cache_key)
    if cached_raw is not None:
        return members_list_adapter.validate_json(cached_raw)

    factory = get_tenant_session_factory(database_name)
    db = factory()
    try:
        service = MemberService(db)
        members_orm = service.list_all()
        member_response = members_list_adapter.validate_python(
            members_orm, from_attributes=True
        )
        serialized = members_list_adapter.dump_json(member_response)
        await cache.set(cache_key, serialized, ex=CACHE_TTL_SECONDS)
        return member_response
    finally:
        db.close()


@admin_member_router.get('/get/members/{client_id}', response_model=list[MemberResponse],
                         status_code=status.HTTP_200_OK)
async def get_members(client_id: int, service: MemberService = Depends(get_service),
                      # current_user=Depends(require_permission('MEMBER:READ'))
                      ) -> list[MemberResponse]:
    return service.get_members(client_id)


# ==============================
# get member for portaria
# ==============================
@admin_member_router.get('/scan/{token}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def scan_member(token: str, service: MemberService = Depends(get_service),
                      # current_user=Depends(require_permission('MEMBER:READ'))
                      ) -> MemberResponse:
    return service.scan_member(token)


@admin_member_router.get('/get-member/{member_id}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def find_member_by_id(member_id: int, service: MemberService = Depends(get_service),
                            # current_user=Depends(require_permission('MEMBER:READ'))
                            ) -> MemberResponse:
    return service.find_member_by_id(member_id)


# ==============================
# Upload de Imagens no Mobile APP
# ==============================

MEDIA_DIR = Path("media")
UPLOAD_DIR = MEDIA_DIR / "member" / "user" / "profileImages"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_TYPES = {
    'image/png': '.png',
    'image/jpeg': '.jpg',
}

MAX_SIZE = 12 * 1024 * 1024

SIGNATURES = {
    ".jpg": lambda data: data.startswith(b"\xff\xd8\xff"),
    ".png": lambda data: data.startswith(b"\x89PNG\r\n\x1a\n"
                                         ),
}


@admin_member_router.post('/images/upload', status_code=status.HTTP_201_CREATED, )
async def upload_image(request: Request, file: UploadFile = File(...)):
    # print("Nome:", file.filename)
    # print("Content-Type:", file.content_type)
    try:
        extension = ALLOWED_TYPES.get(file.content_type)

        if extension is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Formato permitido: PNG ou JPEG.",
            )

        content = await file.read(MAX_SIZE + 1)

        if not content:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O ficheiro está vazio.",
            )

        if len(content) > MAX_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                detail="A imagem não pode exceder 12 MB.",
            )

        # Verifica a assinatura binária do formato declarado.
        if not SIGNATURES[extension](content):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O conteúdo não corresponde ao formato declarado.",
            )

        filename = f"{uuid4().hex}{extension}"
        destination = UPLOAD_DIR / filename

        destination.write_bytes(content)

        relative_url = (
            f"/media/member/user/profileImages/{filename}"
        )

        return {
            "message": "Imagem enviada com sucesso.",
            "filename": filename,
            "url": relative_url,
            "absolute_url": (
                f"{API_CONFIG['BASE_URL']}"
                # f"{str(request.base_url).rstrip('/')}"
                f"{relative_url}"
            ),
        }

    finally:
        await file.close()
