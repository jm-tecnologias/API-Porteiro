
from building.database.base import Base as BuildingBase
# from park.database.base import Base as ParkingBase

# Importar os modelos para que sejam registados em Base.metadata.
from client.database import models
from building.database import models
# from park.database import models

TENANT_TABLES = {
    # "parking_park": {
    #     "metadata": ParkingBase.metadata,
    #     "tables": [
    #         "commercial_car_park",
    #         "commercial_parking_space",
    #         "commercial_parking",
    #         "residential_car_park",
    #         "residential_parking_space",
    #         "vehicle_parking_space",
    #         "vehicle_check_in_out",
    #     ],
    # },
    "building_jat": {
        "metadata": BuildingBase.metadata,
        "tables": [
            "client",
            "member",
            "visitor",
            "vehicle",
            "category",
            "apartment",
            "member_check_in_out",
            "visitor_check_in_out",
            "ordinary_visitor",
            "historic",
        ],
    },
    "client_jat": {
        "metadata": BuildingBase.metadata,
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
        "metadata": BuildingBase.metadata,
        "tables": [
            "client",
            "member",
            "visitor",
            "vehicle",
        ],
    },

}
