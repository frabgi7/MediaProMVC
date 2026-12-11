
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class Escena(BaseEntity):

    def __init__(
        self,
        num_escena,
        cod_produccion,
        cod_localizacion=None,
        descripcion=None,
        complejidad_tecnica=None,
        estado="pendiente",
        guion_asociado=None,
        personajes_involucrados=None,
        tiempo_estimado=None,
        necesidades_especiales=None,
        identificador=None
    ):
        super().__init__(identificador)

        self.num_escena = num_escena
        self.cod_produccion = cod_produccion
        self._cod_localizacion = cod_localizacion
        self._guion_asociado = guion_asociado
        self._descripcion = descripcion
        self._personajes_involucrados = personajes_involucrados
        self._tiempo_estimado = tiempo_estimado
        self._complejidad_tecnica = complejidad_tecnica
        self._necesidades_especiales = necesidades_especiales
        self._estado = estado

    @property
    def num_escena(self):
        return self._num_escena

    @num_escena.setter
    def num_escena(self, valor):
        try:
            valor = int(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El número de escena debe ser un número entero."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "El número de escena debe ser mayor que cero."
            )

        self._num_escena = valor

    @property
    def cod_produccion(self):
        return self._cod_produccion

    @cod_produccion.setter
    def cod_produccion(self, valor):
        try:
            valor = int(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El código de producción debe ser numérico."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "Debe indicar una producción válida."
            )

        self._cod_produccion = valor

    def to_dict(self):
        return {
            "identificador": self.identificador,
            "num_escena": self._num_escena,
            "cod_produccion": self._cod_produccion,
            "cod_localizacion": self._cod_localizacion,
            "guion_asociado": self._guion_asociado,
            "descripcion": self._descripcion,
            "personajes_involucrados": self._personajes_involucrados,
            "tiempo_estimado": self._tiempo_estimado,
            "complejidad_tecnica": self._complejidad_tecnica,
            "necesidades_especiales": self._necesidades_especiales,
            "estado": self._estado
        }

    def __str__(self):
        return (
            f"Escena {self._num_escena} | "
            f"Producción: {self._cod_produccion} | "
            f"Estado: {self._estado}"
        )
