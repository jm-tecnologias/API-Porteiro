from fastapi import APIRouter

from client.routes import client_router

router = APIRouter(prefix="/api")

router.include_router(client_router)

