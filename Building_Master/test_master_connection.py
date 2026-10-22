
from sqlalchemy import text
from Building_Master.database.master_database import master_engine

try:
    with master_engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE(), VERSION()")
        )
        database_name, version = result.one()

        print("Ligação à base central: OK")
        print("Base de dados:", database_name)
        print("Versão MySQL:", version)

except Exception as exc:
    print("Erro de ligação à base central:")
    print(type(exc).__name__, str(exc))
