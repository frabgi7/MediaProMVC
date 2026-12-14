
import traceback
from models.database import Database

print("PROBANDO CONEXION DESDE EJECUTABLE...")

try:
    conexion = Database.conectar()
    print("CONEXION EXITOSA")
    print("Servidor:", conexion.server_info)
    conexion.close()

except Exception as error:
    print("ERROR REAL:", repr(error))
    traceback.print_exc()

input("Presiona ENTER para salir...")
