

from views.console_view import ConsoleView

from controllers.produccion_controller import ProduccionController
from controllers.localizacion_controller import LocalizacionController
from controllers.personal_controller import PersonalController
from controllers.equipo_tecnico_controller import EquipoTecnicoController
from controllers.talento_controller import TalentoController
from controllers.escena_controller import EscenaController
from controllers.plan_rodaje_controller import PlanRodajeController


class MediaProApp:

    def __init__(self):
        self.vista = ConsoleView()

        self.controladores = {
            "1": ("Producciones", ProduccionController()),
            "2": ("Localizaciones", LocalizacionController()),
            "3": ("Personal", PersonalController()),
            "4": ("Equipos técnicos", EquipoTecnicoController()),
            "5": ("Talentos", TalentoController()),
            "6": ("Escenas", EscenaController()),
            "7": ("Planes de rodaje", PlanRodajeController())
        }

    def iniciar(self):
        while True:
            opcion = self.vista.mostrar_menu_principal()

            if opcion == "0":
                self.vista.mostrar_mensaje(
                    "Gracias por utilizar MediaPro MVC."
                )
                break

            if opcion in self.controladores:
                nombre, controlador = self.controladores[opcion]
                self.gestionar_entidad(nombre, controlador)
            else:
                self.vista.mostrar_error(
                    "Seleccione una opción válida."
                )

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
                    identificador = self.vista.solicitar_identificador()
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
                    datos = self.vista.solicitar_datos_nueva_produccion()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Producciones" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_produccion()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # LOCALIZACIONES
                elif nombre == "Localizaciones" and opcion == "4":
                    datos = self.vista.solicitar_datos_nueva_localizacion()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Localizaciones" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_localizacion()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # PERSONAL
                elif nombre == "Personal" and opcion == "4":
                    datos = self.vista.solicitar_datos_nuevo_personal()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Personal" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_personal()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # EQUIPOS TÉCNICOS
                elif nombre == "Equipos técnicos" and opcion == "4":
                    datos = self.vista.solicitar_datos_nuevo_equipo()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Equipos técnicos" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_equipo()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # TALENTOS
                elif nombre == "Talentos" and opcion == "4":
                    datos = self.vista.solicitar_datos_nuevo_talento()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Talentos" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_talento()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # ESCENAS
                elif nombre == "Escenas" and opcion == "4":
                    datos = self.vista.solicitar_datos_nueva_escena()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Escenas" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_escena()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # PLANES DE RODAJE
                elif nombre == "Planes de rodaje" and opcion == "4":
                    datos = self.vista.solicitar_datos_nuevo_plan_rodaje()
                    resultado = controlador.insertar(*datos)
                    self.vista.mostrar_resultado(resultado)

                elif nombre == "Planes de rodaje" and opcion == "5":
                    datos = self.vista.solicitar_datos_actualizar_plan_rodaje()
                    resultado = controlador.actualizar(*datos)
                    self.vista.mostrar_resultado(resultado)

                # ELIMINAR
                elif opcion == "6" and nombre in (
                    "Producciones",
                    "Localizaciones",
                    "Personal",
                    "Equipos técnicos",
                    "Talentos",
                    "Escenas",
                    "Planes de rodaje"
                ):
                    identificador = self.vista.solicitar_identificador()

                    if self.vista.confirmar_eliminacion():
                        resultado = controlador.eliminar(identificador)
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


if __name__ == "__main__":
    aplicacion = MediaProApp()
    aplicacion.iniciar()
