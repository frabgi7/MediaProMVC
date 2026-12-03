
from models.base_entity import BaseEntity


class Localizacion(BaseEntity):

    def __init__(
        self,
        nombre,
        direccion=None,
        tipo=None,
        propietario=None,
        costo=0,
        accesibilidad=None
    ):
        super().__init__()

        self.nombre = nombre
        self._direccion = direccion
        self._tipo = tipo
        self._propietario = propietario
        self.costo = costo
        self._accesibilidad = accesibilidad

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El nombre de la localización es obligatorio.")
        self._nombre = valor.strip()

    @property
    def costo(self):
        return self._costo

    @costo.setter
    def costo(self, valor):
        if float(valor) < 0:
            raise ValueError("El costo no puede ser negativo.")
        self._costo = float(valor)

    def to_dict(self):
        return {
            "nombre": self._nombre,
            "direccion": self._direccion,
            "tipo": self._tipo,
            "propietario": self._propietario,
            "costo": self._costo,
            "accesibilidad": self._accesibilidad
        }

    def __str__(self):
        return (
            f"{self._nombre} | "
            f"{self._tipo or 'Tipo no especificado'} | "
            f"Costo: ${self._costo:,.2f}"
        )
