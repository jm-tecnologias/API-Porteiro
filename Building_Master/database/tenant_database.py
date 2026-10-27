
import os
from dotenv import load_dotenv
import re
from threading import Lock
from typing import Generator

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session

from utils.base import Base
from Building_Master.auth.tenant_access import get_authorized_database_name

_engines: dict[str, Engine] = {}
_session_factories: dict[str, sessionmaker] = {}
_lock = Lock()
load_dotenv()


def get_tenant_session_factory(
    database_name: str,
) -> sessionmaker:

    if not re.fullmatch(r"[A-Za-z0-9_]+", database_name):
        raise ValueError("Nome de base de dados inválido.")

    with _lock:
        if database_name not in _session_factories:
            db_user = str(os.getenv("TENANT_DB_USER"))
            db_password = str(os.getenv("TENANT_DB_PASSWORD"))
            db_host = str(os.getenv("TENANT_DB_HOST"))

            url = (
                f"mysql+pymysql://{db_user}:{db_password}"
                f"@{db_host}:3306/{database_name}"
            )

            engine = create_engine(
                url,
                pool_pre_ping=True,
                pool_size=5,
                max_overflow=10,
            )

            _engines[database_name] = engine

            _session_factories[database_name] = sessionmaker(
                bind=engine,
                autocommit=False,
                autoflush=False,
                expire_on_commit=False,
            )
            # Call function to create table for each db slave
            # create_database_tables(Base, engine)

        return _session_factories[database_name]


def get_slave_database(database_name: str = Depends(get_authorized_database_name)) -> Generator[Session, None, None]:
    factory = get_tenant_session_factory(database_name)
    database = factory()

    try:
        yield database
    finally:
        database.close()


# def create_database_tables(base, engine) -> None:
#     """
#     Importa os modelos e cria as tabelas registadas.
#     """
#
#     print(
#         "Tabelas registadas:",
#         list(base.metadata.tables.keys())
#     )
#
#     base.metadata.create_all(bind=engine)
#
#     print("Tabelas criadas/verificadas com sucesso.")
