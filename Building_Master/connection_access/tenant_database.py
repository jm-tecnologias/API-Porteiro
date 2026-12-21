from utils.config import settings

import re
from threading import Lock
from typing import Generator

from fastapi import Depends
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from Building_Master.connection_access.tenant_access import get_authorized_database_name
from Building_Master.connection_access.tenant_database_schema import TENANT_TABLES


_engines: dict[str, Engine] = {}
_session_factories: dict[str, sessionmaker] = {}
_lock = Lock()


def get_tenant_session_factory(database_name: str) -> sessionmaker:
    if not re.fullmatch(r"[A-Za-z0-9_]+", database_name):
        raise ValueError("Nome de base de dados inválido.")

    factory = _session_factories.get(database_name)
    if factory is not None:
        return factory

    with _lock:
        if database_name not in _session_factories:
            db_user = settings.TENANT_DB_USER
            db_password = settings.TENANT_DB_PASSWORD
            db_host = settings.TENANT_DB_HOST
            db_port = settings.TENANT_DB_PORT

            if not all([db_user, db_password, db_host]):
                raise RuntimeError("Credenciais da base de dados do tenant incompletas.")

            url = (
                f"mysql+pymysql://{db_user}:{db_password}"
                f"@{db_host}:{db_port}/{database_name}"
            )

            engine = create_engine(
                url,
                echo=False,
                pool_pre_ping=True,
                pool_size=15,
                max_overflow=15,
                pool_timeout=15,
                pool_recycle=1800,
            )

            try:
                validate_tenant_schema(database_name, engine)
                new_factory = sessionmaker(
                    bind=engine,
                    autocommit=False,
                    autoflush=False,
                    expire_on_commit=False,
                )
            except Exception:
                engine.dispose()
                raise

            _engines[database_name] = engine
            _session_factories[database_name] = new_factory

        return _session_factories[database_name]


def get_slave_database(
    database_name: str = Depends(get_authorized_database_name),
) -> Generator[Session, None, None]:
    factory = get_tenant_session_factory(database_name)
    database = factory()
    try:
        yield database
    finally:
        database.close()


def validate_tenant_schema(database_name: str, engine: Engine) -> None:
    if database_name not in TENANT_TABLES:
        raise ValueError(f"Base de dados não configurada: {database_name}")

    if engine.url.database != database_name:
        raise RuntimeError(f"A engine não corresponde à base {database_name}")

    config = TENANT_TABLES[database_name]
    metadata = config["metadata"]
    table_names = config["tables"]

    missing_tables = [name for name in table_names if name not in metadata.tables]
    if missing_tables:
        raise RuntimeError(f"Tabelas não registadas nos metadados: {missing_tables}")

    tables = [
        metadata.tables[name]
        for name in table_names
    ]

    with engine.connect() as connection:
        current_database = connection.execute(text("SELECT DATABASE()")).scalar_one_or_none()

    if current_database != database_name:
        raise RuntimeError(f"Base de dados inesperada: {current_database}")

    metadata.create_all(
        bind=engine,
        tables=tables,
        checkfirst=True,
    )

    print(f"Tabelas verificadas/criadas em {database_name}.")
