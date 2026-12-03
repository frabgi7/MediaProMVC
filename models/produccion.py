
from models.base_entity import BaseEntity


class Produccion(BaseEntity):

    def __init__(
        self,
        titulo,
        tipo,
        presupuesto_asignado,
        genero=None,
        director=None,
        estado=None,
        identificador=None
    ):
        super().__init__(identificador)

        self.titulo = titulo
        self.tipo = tipo
        self.presupuesto_asignado = presupuesto_asignado
        self._genero = genero
        self._director = director
        self._estado = estado

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El título es obligatorio.")
        self._titulo = valor.strip()

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El tipo de producción es obligatorio.")
        self._tipo = valor.strip()

    @property
    def presupuesto_asignado(self):
        return self._presupuesto_asignado

    @presupuesto_asignado.setter
    def presupuesto_asignado(self, valor):
        if float(valor) <= 0:
            raise ValueError("El presupuesto debe ser mayor que cero.")
        self._presupuesto_asignado = float(valor)

    def to_dict(self):
        return {
            "identificador": self.identificador,
            "titulo": self._titulo,
            "tipo": self._tipo,
            "presupuesto_asignado": self._presupuesto_asignado,
            "genero": self._genero,
            "director": self._director,
            "estado": self._estado
        }

    def __str__(self):
        return (
            f"{self._titulo} | {self._tipo} | "
            f"Presupuesto: ${self._presupuesto_asignado:,.2f}"
        )
