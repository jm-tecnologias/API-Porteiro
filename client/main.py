from fastapi import APIRouter

from client.member.routes import admin_member_router
from client.member.visitor.routes import admin_visitor_router
from client.routes import admin_client_router

client_router = APIRouter(prefix="/api")

client_router.include_router(admin_client_router)
client_router.include_router(admin_member_router)
client_router.include_router(admin_visitor_router)

