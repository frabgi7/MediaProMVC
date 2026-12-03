
from models.database import Database

try:
    conexion = Database.conectar()

    if conexion:
        print("¡CONEXIÓN EXITOSA!")
        print("Base de datos: imagenes_creativas")
        conexion.close()

except Exception as error:
    print("ERROR DE CONEXIÓN:")
    print(error)
