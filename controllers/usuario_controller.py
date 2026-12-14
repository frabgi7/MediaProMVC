from models.usuario_model import UsuarioModel


class UsuarioController:

    @staticmethod
    def iniciar_sesion(nombre_usuario, contrasena):
        if not nombre_usuario or not contrasena:
            raise ValueError(
                "Debe ingresar usuario y contraseña."
            )

        usuario = UsuarioModel.autenticar(
            nombre_usuario,
            contrasena
        )

        if usuario is None:
            return {
                "exito": False,
                "mensaje": "Usuario o contraseña incorrectos."
            }

        return {
            "exito": True,
            "mensaje": "Inicio de sesión exitoso.",
            "usuario": usuario
        }

    @staticmethod
    def crear_usuario(nombre_usuario, contrasena, id_rol):
        return UsuarioModel.crear_usuario(
            nombre_usuario,
            contrasena,
            id_rol
        )

    @staticmethod
    def listar_usuarios():
        return UsuarioModel.listar_usuarios()

    @staticmethod
    def cambiar_estado_usuario(id_usuario, activo, usuario_actual):
        if not usuario_actual:
            raise PermissionError("No hay una sesión activa.")

        if usuario_actual.get("rol") != "Administrador":
            raise PermissionError(
                "Solo el administrador puede gestionar usuarios."
            )

        if int(id_usuario) == int(usuario_actual["id_usuario"]):
            raise PermissionError(
                "No puedes desactivar tu propia cuenta."
            )

        return UsuarioModel.actualizar_estado_usuario(
            id_usuario,
            activo
        )

    @staticmethod
    def tiene_permiso(usuario, permiso):
        if not usuario:
            return False

        rol = usuario.get("rol")

        permisos = {
            "Administrador": [
                "consultar",
                "crear",
                "actualizar",
                "eliminar",
                "reportes",
                "usuarios"
            ],
            "Operador": [
                "consultar",
                "crear",
                "actualizar",
                "reportes"
            ]
        }

        return permiso in permisos.get(rol, [])