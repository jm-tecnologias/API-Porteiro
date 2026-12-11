from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from Building_Master.building_database.dao import BuildingDatabaseDAO
from Building_Master.connection_access.master_database import MasterSessionLocal


class BuildingDatabaseService:
    def __init__(self, database: Session):
        self.dao = BuildingDatabaseDAO(database)

    def find_configs(self, database_name: str, user_id: int):
        configs = self.dao.find_config(database_name, user_id)
        if configs is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Configuração da base de dados não encontrada; Serviço/acesso indisponivel/restringido!")

        if len(configs) > 2:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Existe mais de uma base de dados activa para este edifício.",
            )
        return configs[0].database_name



# from building.database import models
# database = MasterSessionLocal()
# try:
#     service = BuildingDatabaseService(database)
#
#     build = service.find_configs("building", 1)
#     print(build)
#
# finally:
#     database.close()
