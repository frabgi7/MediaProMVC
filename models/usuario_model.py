
import hashlib
import hmac
import secrets

from models.database import Database


class UsuarioModel:

    ITERACIONES = 310000
    LONGITUD_SALT = 16

    @staticmethod
    def generar_hash(contrasena, salt=None, iteraciones=None):
        if not contrasena:
            raise ValueError("La contraseña no puede estar vacía.")

        if salt is None:
            salt = secrets.token_bytes(UsuarioModel.LONGITUD_SALT)

        if iteraciones is None:
            iteraciones = UsuarioModel.ITERACIONES

        hash_bytes = hashlib.pbkdf2_hmac(
            "sha256",
            contrasena.encode("utf-8"),
            salt,
            iteraciones
        )

        return hash_bytes.hex(), salt.hex()

    @staticmethod
    def verificar_contrasena(contrasena, password_hash, salt, iteraciones):
        hash_calculado, _ = UsuarioModel.generar_hash(
            contrasena,
            bytes.fromhex(salt),
            iteraciones
        )

        return hmac.compare_digest(hash_calculado, password_hash)

    @staticmethod
    def crear_usuario(nombre_usuario, contrasena, id_rol):
        nombre_usuario = nombre_usuario.strip()

        if not nombre_usuario:
            raise ValueError("El nombre de usuario es obligatorio.")

        if len(contrasena) < 8:
            raise ValueError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        if id_rol not in (1, 2):
            raise ValueError("El rol seleccionado no es válido.")

        password_hash, salt = UsuarioModel.generar_hash(contrasena)

        conexion = None
        cursor = None

        try:
            conexion = Database.conectar()
            cursor = conexion.cursor()

            cursor.execute(
                """
                INSERT INTO usuarios (
                    nombre_usuario,
                    password_hash,
                    salt,
                    iteraciones,
                    id_rol
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    nombre_usuario,
                    password_hash,
                    salt,
                    UsuarioModel.ITERACIONES,
                    id_rol
                )
            )

            conexion.commit()

            return {
                "exito": True,
                "mensaje": "Usuario creado correctamente.",
                "id_usuario": cursor.lastrowid
            }

        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()

            raise RuntimeError(
                f"No fue posible crear el usuario: {error}"
            ) from error

        finally:
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()

    @staticmethod
    def autenticar(nombre_usuario, contrasena):
        conexion = None
        cursor = None

        try:
            conexion = Database.conectar()
            cursor = conexion.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT
                    u.id_usuario,
                    u.nombre_usuario,
                    u.password_hash,
                    u.salt,
                    u.iteraciones,
                    u.activo,
                    r.id_rol,
                    r.nombre AS rol
                FROM usuarios u
                INNER JOIN roles r
                    ON u.id_rol = r.id_rol
                WHERE u.nombre_usuario = %s
                LIMIT 1
                """,
                (nombre_usuario.strip(),)
            )

            usuario = cursor.fetchone()

            if not usuario or not usuario["activo"]:
                return None

            contrasena_valida = UsuarioModel.verificar_contrasena(
                contrasena,
                usuario["password_hash"],
                usuario["salt"],
                usuario["iteraciones"]
            )

            if not contrasena_valida:
                return None

            return {
                "id_usuario": usuario["id_usuario"],
                "nombre_usuario": usuario["nombre_usuario"],
                "id_rol": usuario["id_rol"],
                "rol": usuario["rol"]
            }

        except Exception as error:
            raise RuntimeError(
                f"Error durante la autenticación: {error}"
            ) from error

        finally:
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()

    @staticmethod
    def listar_usuarios():
        resultado = Database.ejecutar_procedimiento(
            "sp_ListarUsuarios"
        )

        return resultado.get("datos", [])

    @staticmethod
    def actualizar_estado_usuario(id_usuario, activo):
        if not str(id_usuario).isdigit() or int(id_usuario) <= 0:
            raise ValueError("El ID del usuario no es válido.")

        if activo not in (0, 1, False, True):
            raise ValueError("El estado seleccionado no es válido.")

        resultado = Database.ejecutar_procedimiento(
            "sp_ActualizarEstadoUsuario",
            (int(id_usuario), int(activo))
        )

        return {
            "exito": True,
            "mensaje": "Estado del usuario actualizado correctamente.",
            "datos": resultado.get("datos", [])
        }
