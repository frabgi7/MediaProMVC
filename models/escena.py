
from models.base_entity import BaseEntity


class Escena(BaseEntity):

    def __init__(
        self,
        num_escena,
        cod_produccion,
        cod_localizacion=None,
        descripcion=None,
        complejidad_tecnica=None,
        estado="pendiente"
    ):
        super().__init__()

        self.num_escena = num_escena
        self.cod_produccion = cod_produccion
        self._cod_localizacion = cod_localizacion
        self._descripcion = descripcion
        self._complejidad_tecnica = complejidad_tecnica
        self._estado = estado

    @property
    def num_escena(self):
        return self._num_escena

    @num_escena.setter
    def num_escena(self, valor):
        if int(valor) <= 0:
            raise ValueError("El número de escena debe ser mayor que cero.")
        self._num_escena = int(valor)

    @property
    def cod_produccion(self):
        return self._cod_produccion

    @cod_produccion.setter
    def cod_produccion(self, valor):
        if int(valor) <= 0:
            raise ValueError("Debe indicar una producción válida.")
        self._cod_produccion = int(valor)

    def to_dict(self):
        return {
            "num_escena": self._num_escena,
            "cod_produccion": self._cod_produccion,
            "cod_localizacion": self._cod_localizacion,
            "descripcion": self._descripcion,
            "complejidad_tecnica": self._complejidad_tecnica,
            "estado": self._estado
        }

    def __str__(self):
        return (
            f"Escena {self._num_escena} | "
            f"Producción: {self._cod_produccion} | "
            f"Estado: {self._estado}"
        )
