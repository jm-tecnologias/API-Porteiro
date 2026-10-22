
from fastapi import Depends, APIRouter
from sqlalchemy import text
from sqlalchemy.orm import Session

# from Building_Master.auth.dependencies import get_current_user
from Building_Master.database.tenant_database import get_slave_database
from Building_Master.auth.token_dependencies import get_current_user

building_router = APIRouter(prefix='/test', tags=['Buildings'])


@building_router.get("/debug/tenant")
def debug_tenant(
    database: Session = Depends(get_slave_database),
    identity: dict = Depends(get_current_user),
):

    current_database = database.execute(
        text("SELECT DATABASE()")
    ).scalar_one()

    return {
        "user_id": identity["user_id"],
        "database": current_database,
    }
