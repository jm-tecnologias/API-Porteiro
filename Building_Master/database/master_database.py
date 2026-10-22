import os
from dotenv import load_dotenv
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from Building_Master.database.base import Base
load_dotenv()
MASTER_DATABASE_URL = str(os.getenv("MASTER_DATABASE_URL"))

master_engine = create_engine(
    MASTER_DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=15,
)

MasterSessionLocal = sessionmaker(
    bind=master_engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


def get_master_database() -> Generator[Session, None, None]:
    database = MasterSessionLocal()
    try:
        yield database
    finally:
        database.close()


def create_database_tables() -> None:
    """
    Importa os modelos e cria as tabelas registadas.
    """
    from Building_Master.database.schema.building_schema import BuildingSchema
    from Building_Master.database.schema.employee_schema import EmployeeSchema
    from Building_Master.database.schema.user_schema import UserSchema
    from Building_Master.database.schema.user_building_schema import UserBuildingsSchema
    from Building_Master.database.schema.building_databases_schema import BuildingDatabasesSchema
    from Building_Master.database.schema.department_schema import DepartmentSchema
    from Building_Master.database.schema.department_employee_schema import DepartmentEmployeeSchema
    from Building_Master.database.schema.permission_schema import PermissionSchema
    from Building_Master.database.schema.profile_schema import ProfileSchema
    from Building_Master.database.schema.profile_permission_schema import ProfilePermissionSchema
    from Building_Master.database.schema.user_profile_schema import UserProfileSchema
    print(
        "Tabelas registadas:",
        list(Base.metadata.tables.keys())
    )

    Base.metadata.create_all(bind=master_engine)

    print("Tabelas criadas/verificadas com sucesso.")
