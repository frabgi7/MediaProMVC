
from utils.exceptions import ErrorAplicacion


class BaseController:
    modelo = None
    nombre_entidad = "registro"

    def _ejecutar(self, operacion, *parametros):
        try:
            resultado = operacion(*parametros)

            if resultado is None:
                return {
                    "exito": False,
                    "datos": [],
                    "mensaje": f"No hubo respuesta al operar con {self.nombre_entidad}."
                }

            return resultado

        except ErrorAplicacion as error:
            return {
                "exito": False,
                "datos": [],
                "mensaje": str(error)
            }

        except Exception as error:
            return {
                "exito": False,
                "datos": [],
                "mensaje": f"Error en {self.nombre_entidad}: {error}"
            }

    def listar(self):
        return self._ejecutar(self.modelo.listar)

    def obtener(self, identificador):
        resultado = self._ejecutar(
            self.modelo.obtener,
            identificador
        )

        if resultado.get("exito") and not resultado.get("datos"):
            return {
                "exito": False,
                "datos": [],
                "mensaje": f"No se encontró {self.nombre_entidad} con ID {identificador}."
            }

        return resultado

    def buscar(self, texto):
        if not texto or not str(texto).strip():
            return {
                "exito": False,
                "datos": [],
                "mensaje": "Debe ingresar un texto para buscar."
            }

        return self._ejecutar(self.modelo.buscar, texto)

    def insertar(self, *parametros):
        return self._ejecutar(self.modelo.insertar, *parametros)

    def actualizar(self, *parametros):
        return self._ejecutar(self.modelo.actualizar, *parametros)

    def eliminar(self, identificador):
        return self._ejecutar(self.modelo.eliminar, identificador)
