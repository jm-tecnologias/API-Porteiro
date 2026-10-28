import os
from dotenv import load_dotenv
import re
from threading import Lock
from typing import Generator
from sqlalchemy import text

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session

from Building_Master.database.tenant_database_schema import TENANT_TABLES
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

            try:
                create_database_tables(database_name, engine)

                factory = sessionmaker(
                    bind=engine,
                    autocommit=False,
                    autoflush=False,
                    expire_on_commit=False,
                )

            except Exception:
                engine.dispose()
                raise

            _engines[database_name] = engine
            _session_factories[database_name] = factory

        return _session_factories[database_name]


def get_slave_database(database_name: str = Depends(get_authorized_database_name)) -> Generator[Session, None, None]:
    factory = get_tenant_session_factory(database_name)
    database = factory()

    try:
        yield database
    finally:
        database.close()


def create_database_tables(
    database_name: str,
    engine: Engine,
) -> None:

    if database_name not in TENANT_TABLES:
        raise ValueError(
            f"Base de dados não configurada: {database_name}"
        )

    if engine.url.database != database_name:
        raise RuntimeError(
            f"A engine não corresponde à base {database_name}"
        )

    config = TENANT_TABLES[database_name]
    metadata = config["metadata"]
    table_names = config["tables"]

    missing_tables = [
        name for name in table_names
        if name not in metadata.tables
    ]

    if missing_tables:
        raise RuntimeError(
            f"Tabelas não registadas nos metadados: {missing_tables}"
        )

    tables = [
        metadata.tables[name]
        for name in table_names
    ]

    with engine.connect() as connection:
        current_database = connection.execute(
            text("SELECT DATABASE()")
        ).scalar_one_or_none()

    if current_database != database_name:
        raise RuntimeError(
            f"Base de dados inesperada: {current_database}"
        )

    metadata.create_all(
        bind=engine,
        tables=tables,
        checkfirst=True,
    )

    print(f"Tabelas verificadas/criadas em {database_name}.")