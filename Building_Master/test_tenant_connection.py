#
# from sqlalchemy import text
# from Building_Master.database.tenant_database import (
#     get_tenant_session_factory,
# )
#
# database_name = "building_1"
#
# try:
#     factory = get_tenant_session_factory(database_name)
#
#     with factory() as database:
#         result = database.execute(
#             text("SELECT DATABASE()")
#         )
#         actual_database = result.scalar_one()
#
#         print("Ligação operacional: OK")
#         print("Base solicitada:", database_name)
#         print("Base ligada:", actual_database)
#
#         assert actual_database == database_name
#
# except Exception as exc:
#     print("Erro na ligação operacional:")
#     print(type(exc).__name__, str(exc))
