
from models.database import Database

print("PROBANDO CONEXION A MARIADB...")

try:
    conexion = Database.conectar()
    print("CONEXION EXITOSA")
    print("Servidor:", conexion.get_server_info())
    conexion.close()

except Exception as error:
    print("ERROR REAL:", repr(error))
    import traceback
    traceback.print_exc()

input("Presiona ENTER para salir...")
