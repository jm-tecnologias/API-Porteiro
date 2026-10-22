from pathlib import Path
from uuid import uuid4
from fastapi import APIRouter, Depends, status, Request, UploadFile, File, HTTPException, Header
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from building.auth.user.employee.dependency import security
from client.member.MemberDashboardResponse import DashboardResponse
from client.member.model import MemberModel, MemberResponse
from client.member.service import MemberService
from utils.apiConfig import API_CONFIG
from building.database.database import get_database

member_router = APIRouter(prefix='/client/member', tags=['Buildings', 'Clients', 'Members'])


def get_service(database: Session = Depends(get_database)) -> MemberService:
    return MemberService(database)


@member_router.get('/dashboard/get', response_model=DashboardResponse, status_code=status.HTTP_200_OK)
async def get_dashboard_data(credentials: HTTPAuthorizationCredentials = Depends(security),
                             service: MemberService = Depends(get_service)) -> DashboardResponse:
    token = credentials.credentials
    return service.populate_dashboard(token)


@member_router.patch('/update/profile/{token}', response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def update(token: str, model: MemberModel, service: MemberService = Depends(get_service)) -> MemberResponse:
    return service.update_by_logged_client(token, model)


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


@member_router.post('/images/upload', status_code=status.HTTP_201_CREATED, )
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
