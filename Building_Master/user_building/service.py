from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.user_building.dao import UserBuildingDAO
from Building_Master.user_building.model import UserBuildingResponse


class UserBuildingService:
    def __init__(self, database: Session):
        self.dao = UserBuildingDAO(database)

    def list_associations(self, user_id: int) -> list[UserBuildingResponse]:
        users_building = self.dao.list_associations(user_id)

        if len(users_building) == 0:
            HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Utilizador sem edifício associado.")

        if len(users_building) > 2:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Utilizador associado a vários edifícios. É necessário seleccionar um contexto autorizado.")

        if users_building is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Não tem autorização para aceder a este edifício.",
            )
        return users_building
