
import mysql.connector
from mysql.connector import Error

from config import Config


class Database:

    @staticmethod
    def conectar():
        try:
            conexion = mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                database=Config.DB_NAME,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                use_pure=True
            )

            if not conexion.is_connected():
                conexion.close()
                raise ConnectionError(
                    "La conexión con la base de datos no está activa."
                )

            return conexion

        except Error as error:
            raise ConnectionError(
                f"No fue posible conectar con la base de datos: {error}"
            ) from error

    @staticmethod
    def ejecutar_procedimiento(nombre, parametros=()):
        conexion = None
        cursor = None

        try:
            conexion = Database.conectar()
            cursor = conexion.cursor(dictionary=True)

            resultados = cursor.callproc(nombre, parametros)

            datos = []

            for resultado in cursor.stored_results():
                datos.extend(resultado.fetchall())

            conexion.commit()

            return {
                "exito": True,
                "datos": datos,
                "parametros": resultados
            }

        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()

            raise RuntimeError(
                f"Error al ejecutar {nombre}: {error}"
            ) from error

        finally:
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()
