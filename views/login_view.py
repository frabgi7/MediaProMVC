
class LoginView:

    @staticmethod
    def solicitar_credenciales():
        print("\n" + "=" * 50)
        print("       MEDIAPRO - INICIO DE SESIÓN")
        print("       IMÁGENES CREATIVAS S.A.")
        print("=" * 50)

        usuario = input("Usuario: ").strip()

        import getpass

        contrasena = getpass.getpass("Contraseña: ")

        return usuario, contrasena

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(f"\n{mensaje}")

    @staticmethod
    def mostrar_bienvenida(usuario):
        print("\n" + "=" * 50)
        print("       ACCESO AUTORIZADO")
        print("=" * 50)
        print(f"Bienvenido: {usuario['nombre_usuario']}")
        print(f"Rol: {usuario['rol']}")
        print("=" * 50)

    @staticmethod
    def pausar():
        input("\nPresione ENTER para continuar...")
