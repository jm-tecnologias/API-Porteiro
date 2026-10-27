from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from Building_Master.auth.user.employee.dao import UserDAO
from Building_Master.database.master_database import get_master_database
from utils.auth_service import AuthService

security = HTTPBearer(auto_error=True)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    database: Session = Depends(get_master_database),
):
    auth_service = AuthService(
        database=database,
        dao_class=UserDAO,
    )

    user = auth_service.verify_token(credentials.credentials)

    return user
