
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class Persona(BaseEntity):

    def __init__(self, nombres, apellidos, identificador=None):
        super().__init__(identificador)

        self.nombres = nombres
        self.apellidos = apellidos

    @property
    def nombres(self):
        return self._nombres

    @nombres.setter
    def nombres(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion("Los nombres son obligatorios.")

        if len(valor.strip()) > 100:
            raise ErrorValidacion("Los nombres no pueden superar 100 caracteres.")

        self._nombres = valor.strip()

    @property
    def apellidos(self):
        return self._apellidos

    @apellidos.setter
    def apellidos(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion("Los apellidos son obligatorios.")

        if len(valor.strip()) > 100:
            raise ErrorValidacion("Los apellidos no pueden superar 100 caracteres.")

        self._apellidos = valor.strip()

    def to_dict(self):
        return {
            "nombres": self._nombres,
            "apellidos": self._apellidos
        }

    def __str__(self):
        return f"{self._nombres} {self._apellidos}"
