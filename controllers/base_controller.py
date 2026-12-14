
from utils.exceptions import ErrorAplicacion
from models.auditoria_model import AuditoriaModel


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
                    "mensaje": (
                        f"No hubo respuesta al operar con "
                        f"{self.nombre_entidad}."
                    )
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
                "mensaje": (
                    f"Error en {self.nombre_entidad}: {error}"
                )
            }

    def _registrar_auditoria(self, resultado, accion, id_registro=None):
        if not resultado.get("exito"):
            return resultado

        usuario = getattr(self, "usuario_actual", None)

        if not usuario:
            return resultado

        if id_registro is None:
            datos = resultado.get("datos", [])

            if datos and isinstance(datos[0], dict):
                for campo, valor in datos[0].items():
                    nombre = campo.lower()

                    if (
                        nombre == "id"
                        or nombre.startswith("id_")
                        or nombre.startswith("cod_")
                    ):
                        id_registro = valor
                        break

        try:
            AuditoriaModel.registrar(
                usuario=usuario,
                accion=accion,
                entidad=self.nombre_entidad,
                id_registro=id_registro,
                descripcion=f"{accion.capitalize()} de {self.nombre_entidad}."
            )

        except Exception as error:
            mensaje_actual = resultado.get("mensaje", "")
            resultado["mensaje"] = (
                f"{mensaje_actual}\n"
                f"ADVERTENCIA: La operación se realizó, "
                f"pero no se pudo registrar en auditoría: {error}"
            )

        return resultado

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
                "mensaje": (
                    f"No se encontró {self.nombre_entidad} "
                    f"con ID {identificador}."
                )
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
        resultado = self._ejecutar(
            self.modelo.insertar,
            *parametros
        )

        return self._registrar_auditoria(resultado, "CREAR")

    def actualizar(self, *parametros):
        resultado = self._ejecutar(
            self.modelo.actualizar,
            *parametros
        )

        id_registro = parametros[0] if parametros else None

        return self._registrar_auditoria(
            resultado,
            "ACTUALIZAR",
            id_registro
        )

    def eliminar(self, identificador):
        resultado = self._ejecutar(
            self.modelo.eliminar,
            identificador
        )

        return self._registrar_auditoria(
            resultado,
            "ELIMINAR",
            identificador
        )
