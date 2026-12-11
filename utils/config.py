
import os
from pathlib import Path
from dotenv import load_dotenv


# Diretório principal do projecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Primeiro, carregar o ficheiro .env principal
load_dotenv(BASE_DIR / ".env")

# Identificar o ambiente
APP_ENV = os.getenv("APP_ENV", "development").lower().strip()

# Validar o ambiente
if APP_ENV not in ("development", "production"):
    raise RuntimeError(
        f"Ambiente inválido: {APP_ENV}. "
        "Utilize development ou production."
    )

# Carregar as configurações específicas
ENV_FILE = BASE_DIR / f".env.{APP_ENV}"

if not ENV_FILE.exists():
    raise RuntimeError(
        f"Ficheiro de ambiente não encontrado: {ENV_FILE}"
    )

load_dotenv(ENV_FILE, override=False)


class Settings:

    APP_ENV = APP_ENV

    IS_DEVELOPMENT = APP_ENV == "development"
    IS_PRODUCTION = APP_ENV == "production"

    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")
    TOKEN_EXPIRE_MINUTES = int(
        os.getenv("TOKEN_EXPIRE_MINUTES", "300")
    )

    MASTER_DATABASE_URL = os.getenv("MASTER_DATABASE_URL")

    TENANT_DB_USER = os.getenv("TENANT_DB_USER")
    TENANT_DB_PASSWORD = os.getenv("TENANT_DB_PASSWORD")
    TENANT_DB_HOST = os.getenv("TENANT_DB_HOST")
    TENANT_DB_PORT = os.getenv("TENANT_DB_PORT")

    API_BASE_URL = os.getenv("API_BASE_URL")

    DEBUG = IS_DEVELOPMENT

    def validate(self):
        required = [
            "MASTER_DATABASE_URL",
            "SECRET_KEY",
            "ALGORITHM",
            "TOKEN_EXPIRE_MINUTES",
            "TENANT_DB_USER",
            "TENANT_DB_PASSWORD",
            "TENANT_DB_HOST",
            "API_BASE_URL",
            "TENANT_DB_PORT",
        ]
        missing = [
            name for name in required
            if not getattr(self, name)
        ]

        if missing:
            raise RuntimeError(
                "Variáveis de ambiente não configuradas: "
                + ", ".join(missing)
            )


settings = Settings()
settings.validate()
