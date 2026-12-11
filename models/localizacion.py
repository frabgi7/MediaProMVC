
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class Localizacion(BaseEntity):

    def __init__(
        self,
        nombre,
        direccion=None,
        tipo=None,
        propietario=None,
        costo=0,
        accesibilidad=None,
        coordenadas=None,
        caracteristicas=None,
        permisos_necesarios=None,
        limitaciones_uso=None,
        facilidades=None,
        identificador=None
    ):
        super().__init__(identificador)

        self.nombre = nombre
        self._direccion = direccion
        self._coordenadas = coordenadas
        self._tipo = tipo
        self._propietario = propietario
        self._caracteristicas = caracteristicas
        self._permisos_necesarios = permisos_necesarios
        self.costo = costo
        self._limitaciones_uso = limitaciones_uso
        self._facilidades = facilidades
        self._accesibilidad = accesibilidad

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion(
                "El nombre de la localización es obligatorio."
            )

        if len(valor.strip()) > 150:
            raise ErrorValidacion(
                "El nombre no puede superar 150 caracteres."
            )

        self._nombre = valor.strip()

    @property
    def costo(self):
        return self._costo

    @costo.setter
    def costo(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El costo de la localización debe ser numérico."
            )

        if valor < 0:
            raise ErrorValidacion(
                "El costo no puede ser negativo."
            )

        self._costo = valor

    def to_dict(self):
        return {
            "identificador": self.identificador,
            "nombre": self._nombre,
            "direccion": self._direccion,
            "coordenadas": self._coordenadas,
            "tipo": self._tipo,
            "propietario": self._propietario,
            "caracteristicas": self._caracteristicas,
            "permisos_necesarios": self._permisos_necesarios,
            "costo": self._costo,
            "limitaciones_uso": self._limitaciones_uso,
            "facilidades": self._facilidades,
            "accesibilidad": self._accesibilidad
        }

    def __str__(self):
        return (
            f"{self._nombre} | "
            f"{self._tipo or 'Tipo no especificado'} | "
            f"Costo: ${self._costo:,.2f}"
        )
