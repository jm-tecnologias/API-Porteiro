from client.database.base import Base as ClientBase
from building.database.base import Base as BuildingBase

# Importar os modelos para que sejam registados em Base.metadata.
from client.database import models
from building.database import models

TENANT_TABLES = {
    "building_jat": {
        "metadata": BuildingBase.metadata,
        "tables": [
            "apartment",
            "member_check_in_out",
            "visitor_check_in_out",
            "ordinary_visitor",
            "historic",
        ],
    },
    "client_jat": {
        "metadata": ClientBase.metadata,
        "tables": [
            "client",
            "member",
            "visitor",
        ],
    },

    "building_mbt": {
        "metadata": BuildingBase.metadata,
        "tables": [
            "apartment",
            "member_check_in_out",
            "visitor_check_in_out",
            "ordinary_visitor",
            "historic",
        ],
    },
    "client_mbt": {
        "metadata": ClientBase.metadata,
        "tables": [
            "client",
            "member",
            "visitor",
        ],
    },

}


# databases = {
#     database_name: config
#     for database_name, config in TENANT_TABLES.items()
#     if database_name.startswith("client")
# }
# print(databases)
from fastapi import HTTPException, status


# def get_tenant_database_name(tenant_id: int) -> str:
#     for database_name, config in TENANT_TABLES.items():
#         if config["id"] == tenant_id:
#             return database_name
#
#     raise HTTPException(
#         status_code=status.HTTP_404_NOT_FOUND,
#         detail="Não existe uma base de dados para o ID indicado.",
#     )
#
#
# database_name = get_tenant_database_name(1)
#
# print(database_name)
# # building_1