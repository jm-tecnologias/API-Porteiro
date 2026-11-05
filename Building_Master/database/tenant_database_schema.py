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
            "vehicle",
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
            "vehicle",
        ],
    },

}
