
from views.console_view import ConsoleView
from views.reportes_view import ReportesView
from views.login_view import LoginView
from views.usuarios_view import UsuariosView
from views.grafico_view import GraficoView

from controllers.produccion_controller import ProduccionController
from controllers.localizacion_controller import LocalizacionController
from controllers.personal_controller import PersonalController
from controllers.equipo_tecnico_controller import EquipoTecnicoController
from controllers.talento_controller import TalentoController
from controllers.escena_controller import EscenaController
from controllers.plan_rodaje_controller import PlanRodajeController
from controllers.reporte_controller import ReporteController
from controllers.usuario_controller import UsuarioController


class MediaProApp:

    def __init__(self):
        self.vista = ConsoleView()
        self.vista_reportes = ReportesView()
        self.vista_usuarios = UsuariosView()
        self.usuario_actual = None

        self.controladores = {
            "1": ("Producciones", ProduccionController()),
            "2": ("Localizaciones", LocalizacionController()),
            "3": ("Personal", PersonalController()),
            "4": ("Equipos técnicos", EquipoTecnicoController()),
            "5": ("Talentos", TalentoController()),
            "6": ("Escenas", EscenaController()),
            "7": ("Planes de rodaje", PlanRodajeController())
        }

    # ==========================================
    # INICIO DE SESIÓN
    # ==========================================

    def iniciar_sesion(self):

        intentos = 3

        while intentos > 0:

            usuario, contrasena = LoginView.solicitar_credenciales()

            try:
                resultado = UsuarioController.iniciar_sesion(
                    usuario,
                    contrasena
                )

                if resultado["exito"]:
                    self.usuario_actual = resultado["usuario"]

                    LoginView.mostrar_bienvenida(
                        self.usuario_actual
                    )

                    return True

                intentos -= 1

                LoginView.mostrar_mensaje(
                    resultado["mensaje"]
                )

                if intentos > 0:
                    print(f"Intentos restantes: {intentos}")

            except Exception as error:
                LoginView.mostrar_mensaje(
                    f"Error de autenticación: {error}"
                )
                return False

        LoginView.mostrar_mensaje(
            "Se agotaron los intentos. Acceso denegado."
        )

        return False

    # ==========================================
    # APLICACIÓN PRINCIPAL
    # ==========================================

    def iniciar(self):

        if not self.iniciar_sesion():
            return

        while True:

            opcion = self.vista.mostrar_menu_principal(
                self.usuario_actual
            )

            if opcion == "0":
                self.vista.mostrar_mensaje(
                    "Gracias por utilizar MediaPro MVC."
                )
                break

            if opcion in self.controladores:

                nombre, controlador = self.controladores[opcion]

                controlador.usuario_actual = self.usuario_actual

                self.gestionar_entidad(nombre, controlador)

            elif opcion == "8":

                self.gestionar_reportes()

            elif opcion == "9":

                if UsuarioController.tiene_permiso(
                    self.usuario_actual,
                    "usuarios"
                ):
                    self.gestionar_usuarios()
                else:
                    self.vista.mostrar_error(
                        "Acceso denegado. Solo el administrador "
                        "puede gestionar usuarios."
                    )

            elif opcion == "10":

                try:
                    GraficoView.mostrar()
                except Exception as error:
                    self.vista.mostrar_error(
                        f"No fue posible abrir el gráfico: {error}"
                    )

            else:
                self.vista.mostrar_error(
                    "Seleccione una opción válida."
                )

    # ==========================================
    # GESTIÓN DE ENTIDADES
    # ==========================================

    def gestionar_entidad(self, nombre, controlador):

        while True:

            opcion = self.vista.mostrar_menu_crud(nombre)

            if opcion == "0":
                break

            try:

                if opcion == "1":

                    resultado = controlador.listar()
                    self.vista.mostrar_resultado(resultado)

                elif opcion == "2":

                    identificador = (
                        self.vista.solicitar_identificador()
                    )

                    resultado = controlador.obtener(identificador)
                    self.vista.mostrar_resultado(resultado)

                elif opcion == "3":

                    texto = self.vista.solicitar_dato(
                        "Ingrese el texto que desea buscar"
                    )

                    resultado = controlador.buscar(texto)
                    self.vista.mostrar_resultado(resultado)

                # PRODUCCIONES

                elif nombre == "Producciones" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nueva_produccion()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Producciones" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_produccion()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # LOCALIZACIONES

                elif nombre == "Localizaciones" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nueva_localizacion()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Localizaciones" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_localizacion()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # PERSONAL

                elif nombre == "Personal" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nuevo_personal()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Personal" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_personal()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # EQUIPOS TÉCNICOS

                elif nombre == "Equipos técnicos" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nuevo_equipo()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Equipos técnicos" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_equipo()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # TALENTOS

                elif nombre == "Talentos" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nuevo_talento()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Talentos" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_talento()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # ESCENAS

                elif nombre == "Escenas" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nueva_escena()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Escenas" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_escena()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # PLANES DE RODAJE

                elif nombre == "Planes de rodaje" and opcion == "4":

                    datos = (
                        self.vista.solicitar_datos_nuevo_plan_rodaje()
                    )

                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Planes de rodaje" and opcion == "5":

                    datos = (
                        self.vista.solicitar_datos_actualizar_plan_rodaje()
                    )

                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # ELIMINAR

                elif opcion == "6":

                    if not UsuarioController.tiene_permiso(
                        self.usuario_actual,
                        "eliminar"
                    ):
                        self.vista.mostrar_error(
                            "Acceso denegado. Solo el administrador "
                            "puede eliminar registros."
                        )

                    else:

                        identificador = (
                            self.vista.solicitar_identificador()
                        )

                        if self.vista.confirmar_eliminacion():

                            resultado = controlador.eliminar(
                                identificador
                            )

                            self.vista.mostrar_resultado(resultado)

                        else:
                            self.vista.mostrar_mensaje(
                                "Eliminación cancelada."
                            )

                elif opcion in ("4", "5", "6"):

                    self.vista.mostrar_mensaje(
                        "El CRUD de esta entidad se habilitará próximamente."
                    )

                else:

                    self.vista.mostrar_error(
                        "Seleccione una opción válida."
                    )

            except ValueError as error:

                self.vista.mostrar_error(str(error))

            except Exception as error:

                self.vista.mostrar_error(
                    f"No fue posible completar la operación: {error}"
                )

            self.vista.pausar()

    # ==========================================
    # COMPROBANTES Y REPORTES
    # ==========================================

    def gestionar_reportes(self):

        if not UsuarioController.tiene_permiso(
            self.usuario_actual,
            "reportes"
        ):
            self.vista.mostrar_error(
                "No tiene permisos para acceder a los reportes."
            )
            return

        while True:

            opcion = self.vista_reportes.mostrar_menu()

            if opcion == "0":
                break

            try:

                if opcion == "1":

                    id_comprobante = (
                        self.vista_reportes.solicitar_id_comprobante()
                    )

                    mensaje = ReporteController.generar_pdf_comprobante(
                        id_comprobante
                    )

                    self.vista_reportes.mostrar_mensaje(mensaje)

                elif opcion == "2":

                    fecha_inicio, fecha_fin = (
                        self.vista_reportes.solicitar_fechas()
                    )

                    mensaje = ReporteController.generar_excel_comprobantes(
                        fecha_inicio,
                        fecha_fin
                    )

                    self.vista_reportes.mostrar_mensaje(mensaje)

                elif opcion == "3":

                    fecha_inicio, fecha_fin = (
                        self.vista_reportes.solicitar_fechas()
                    )

                    comprobantes = (
                        ReporteController.consultar_comprobantes(
                            fecha_inicio,
                            fecha_fin
                        )
                    )

                    self.vista_reportes.mostrar_comprobantes(
                        comprobantes
                    )

                elif opcion == "4":

                    id_comprobante = (
                        self.vista_reportes.solicitar_id_comprobante()
                    )

                    detalle = ReporteController.consultar_detalle(
                        id_comprobante
                    )

                    self.vista_reportes.mostrar_detalle(detalle)

                else:

                    self.vista_reportes.mostrar_mensaje(
                        "Seleccione una opción válida."
                    )

            except ValueError as error:

                self.vista_reportes.mostrar_mensaje(
                    f"ERROR: {error}"
                )

            except Exception as error:

                self.vista_reportes.mostrar_mensaje(
                    f"ERROR: No fue posible completar la operación: {error}"
                )

            self.vista_reportes.pausar()

    # ==========================================
    # ADMINISTRACIÓN DE USUARIOS
    # ==========================================

    def gestionar_usuarios(self):

        if not UsuarioController.tiene_permiso(
            self.usuario_actual,
            "usuarios"
        ):
            self.vista.mostrar_error(
                "No tiene permisos para administrar usuarios."
            )
            return

        while True:

            opcion = self.vista_usuarios.mostrar_menu()

            if opcion == "0":
                break

            try:

                if opcion == "1":

                    nombre_usuario, contrasena, id_rol = (
                        self.vista_usuarios.solicitar_datos_usuario()
                    )

                    resultado = UsuarioController.crear_usuario(
                        nombre_usuario,
                        contrasena,
                        id_rol
                    )

                    self.vista_usuarios.mostrar_mensaje(
                        resultado["mensaje"]
                    )

                    if resultado.get("id_usuario"):
                        print(
                            "ID del nuevo usuario:",
                            resultado["id_usuario"]
                        )

                elif opcion == "2":

                    usuarios = UsuarioController.listar_usuarios()

                    self.vista_usuarios.mostrar_usuarios(usuarios)

                elif opcion == "3":

                    id_usuario = (
                        self.vista_usuarios.solicitar_id_usuario()
                    )

                    resultado = UsuarioController.cambiar_estado_usuario(
                        id_usuario,
                        1,
                        self.usuario_actual
                    )

                    self.vista_usuarios.mostrar_mensaje(
                        resultado["mensaje"]
                    )

                elif opcion == "4":

                    id_usuario = (
                        self.vista_usuarios.solicitar_id_usuario()
                    )

                    resultado = UsuarioController.cambiar_estado_usuario(
                        id_usuario,
                        0,
                        self.usuario_actual
                    )

                    self.vista_usuarios.mostrar_mensaje(
                        resultado["mensaje"]
                    )

                else:

                    self.vista_usuarios.mostrar_mensaje(
                        "Seleccione una opción válida."
                    )

            except ValueError as error:

                self.vista_usuarios.mostrar_mensaje(
                    f"ERROR: {error}"
                )

            except PermissionError as error:

                self.vista_usuarios.mostrar_mensaje(
                    f"ACCESO DENEGADO: {error}"
                )

            except Exception as error:

                self.vista_usuarios.mostrar_mensaje(
                    f"ERROR: No fue posible completar la operación: {error}"
                )

            self.vista_usuarios.pausar()


if __name__ == "__main__":

    aplicacion = MediaProApp()
    aplicacion.iniciar()
