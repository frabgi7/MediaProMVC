
import getpass


class UsuariosView:

    @staticmethod
    def mostrar_menu():
        print("\n" + "=" * 50)
        print("       ADMINISTRACIÓN DE USUARIOS")
        print("=" * 50)
        print("1. Crear usuario")
        print("2. Consultar usuarios")
        print("3. Activar usuario")
        print("4. Desactivar usuario")
        print("0. Volver al menú principal")
        print("=" * 50)

        return input("Seleccione una opción: ").strip()

    @staticmethod
    def solicitar_datos_usuario():
        print("\n--- CREAR USUARIO ---")

        nombre_usuario = input("Nombre de usuario: ").strip()
        contrasena = getpass.getpass("Contraseña: ")
        confirmar = getpass.getpass("Confirmar contraseña: ")

        if contrasena != confirmar:
            raise ValueError("Las contraseñas no coinciden.")

        print("\nRoles disponibles:")
        print("1. Administrador")
        print("2. Operador")

        try:
            id_rol = int(input("Seleccione el rol: "))
        except ValueError:
            raise ValueError("Debe ingresar un número válido.")

        if id_rol not in (1, 2):
            raise ValueError("El rol seleccionado no existe.")

        return nombre_usuario, contrasena, id_rol

    @staticmethod
    def solicitar_id_usuario():
        try:
            return int(input("\nIngrese el ID del usuario: "))
        except ValueError:
            raise ValueError("El ID debe ser numérico.")

    @staticmethod
    def mostrar_usuarios(usuarios):
        print("\n" + "=" * 85)
        print("                    USUARIOS REGISTRADOS")
        print("=" * 85)

        if not usuarios:
            print("No hay usuarios registrados.")
            return

        for usuario in usuarios:
            estado = (
                "Activo"
                if usuario["activo"]
                else "Inactivo"
            )

            print(
                f"ID: {usuario['id_usuario']} | "
                f"Usuario: {usuario['nombre_usuario']} | "
                f"Rol: {usuario['rol']} | "
                f"Estado: {estado} | "
                f"Creado: {usuario['fecha_creacion']}"
            )

        print("=" * 85)

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(f"\n{mensaje}")

    @staticmethod
    def pausar():
        input("\nPresione ENTER para continuar...")

