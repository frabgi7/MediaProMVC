
from models.database import Database


class AuditoriaModel:

    @staticmethod
    def registrar(
        usuario,
        accion,
        entidad,
        id_registro=None,
        descripcion=None
    ):
        if not usuario:
            raise ValueError("No hay un usuario identificado para la auditoría.")

        conexion = None
        cursor = None

        try:
            conexion = Database.conectar()
            cursor = conexion.cursor()

            consulta = """
                INSERT INTO bitacora_auditoria (
                    id_usuario,
                    nombre_usuario,
                    accion,
                    entidad,
                    id_registro,
                    descripcion
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            valores = (
                usuario.get("id_usuario"),
                usuario.get("nombre_usuario"),
                accion.upper(),
                entidad,
                id_registro,
                descripcion
            )

            cursor.execute(consulta, valores)
            conexion.commit()

            return {
                "exito": True,
                "mensaje": "Operación registrada en la bitácora."
            }

        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()

            raise RuntimeError(
                f"No fue posible registrar la auditoría: {error}"
            ) from error

        finally:
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()
