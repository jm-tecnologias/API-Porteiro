from utils.config import settings

from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from Building_Master.database.base import Base

MASTER_DATABASE_URL = settings.MASTER_DATABASE_URL
if not MASTER_DATABASE_URL:
    raise RuntimeError("MASTER_DATABASE_URL não está configurada.")

master_engine = create_engine(
    settings.MASTER_DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True,
    pool_size=60 if settings.IS_PRODUCTION else 10,
    max_overflow=60 if settings.IS_PRODUCTION else 10,
    pool_timeout=20,
    pool_recycle=1800,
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
    from Building_Master.database import models
    print("Ambiente:", settings.APP_ENV)
    print("Tabelas registadas:", list(Base.metadata.tables.keys()))
    Base.metadata.create_all(bind=master_engine)
    print("Tabelas criadas/verificadas com sucesso.")

