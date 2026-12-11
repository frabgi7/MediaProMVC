
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class Produccion(BaseEntity):

    def __init__(
        self,
        titulo,
        tipo,
        presupuesto_asignado,
        genero=None,
        director=None,
        estado=None,
        identificador=None,
        cliente_financiador=None,
        productor_ejecutivo=None,
        fecha_inicio=None,
        duracion_estimada=None,
        etapa_actual=None
    ):
        super().__init__(identificador)

        self.titulo = titulo
        self.tipo = tipo
        self.presupuesto_asignado = presupuesto_asignado

        self._genero = genero
        self._cliente_financiador = cliente_financiador
        self._director = director
        self._productor_ejecutivo = productor_ejecutivo
        self._fecha_inicio = fecha_inicio
        self._duracion_estimada = duracion_estimada
        self._etapa_actual = etapa_actual
        self._estado = estado

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion("El título es obligatorio.")

        if len(valor.strip()) > 150:
            raise ErrorValidacion(
                "El título no puede superar 150 caracteres."
            )

        self._titulo = valor.strip()

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion(
                "El tipo de producción es obligatorio."
            )

        if len(valor.strip()) > 50:
            raise ErrorValidacion(
                "El tipo no puede superar 50 caracteres."
            )

        self._tipo = valor.strip()

    @property
    def presupuesto_asignado(self):
        return self._presupuesto_asignado

    @presupuesto_asignado.setter
    def presupuesto_asignado(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El presupuesto debe ser numérico."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "El presupuesto debe ser mayor que cero."
            )

        self._presupuesto_asignado = valor

    def to_dict(self):
        return {
            "identificador": self.identificador,
            "titulo": self._titulo,
            "tipo": self._tipo,
            "genero": self._genero,
            "cliente_financiador": self._cliente_financiador,
            "director": self._director,
            "productor_ejecutivo": self._productor_ejecutivo,
            "presupuesto_asignado": self._presupuesto_asignado,
            "fecha_inicio": self._fecha_inicio,
            "duracion_estimada": self._duracion_estimada,
            "etapa_actual": self._etapa_actual,
            "estado": self._estado
        }

    def __str__(self):
        return (
            f"{self._titulo} | {self._tipo} | "
            f"Presupuesto: ${self._presupuesto_asignado:,.2f}"
        )
