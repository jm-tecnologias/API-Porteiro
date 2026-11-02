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
    from Building_Master.database import models
    print(
        "Tabelas registadas:",
        list(Base.metadata.tables.keys())
    )

    Base.metadata.create_all(bind=master_engine)

    print("Tabelas criadas/verificadas com sucesso.")
