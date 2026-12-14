
import getpass

from models.usuario_model import UsuarioModel


def crear_administrador():
    print("\n" + "=" * 50)
    print("       CREACIÓN DEL ADMINISTRADOR")
    print("       IMÁGENES CREATIVAS S.A.")
    print("=" * 50)

    nombre_usuario = input("Nombre de usuario: ").strip()

    contrasena = getpass.getpass("Contraseña: ")
    confirmar = getpass.getpass("Confirmar contraseña: ")

    if contrasena != confirmar:
        print("\nLas contraseñas no coinciden.")
        return

    if len(contrasena) < 8:
        print("\nLa contraseña debe tener al menos 8 caracteres.")
        return

    try:
        resultado = UsuarioModel.crear_usuario(
            nombre_usuario,
            contrasena,
            1
        )

        print("\n" + resultado["mensaje"])
        print("Rol asignado: Administrador")
        print("ID de usuario:", resultado["id_usuario"])

    except Exception as error:
        print(f"\nNo fue posible crear el administrador: {error}")


if __name__ == "__main__":
    crear_administrador()
