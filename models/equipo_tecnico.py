
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class EquipoTecnico(BaseEntity):

    def __init__(
        self,
        num_inventario,
        categoria,
        marca=None,
        modelo=None,
        estado=None,
        disponibilidad=None,
        valor=0,
        caracteristicas_tecnicas=None,
        fecha_adquisicion=None,
        seguro=None,
        mantenimientos_programados=None,
        identificador=None
    ):
        super().__init__(identificador)

        self.num_inventario = num_inventario
        self.categoria = categoria
        self._marca = marca
        self._modelo = modelo
        self._caracteristicas_tecnicas = caracteristicas_tecnicas
        self._fecha_adquisicion = fecha_adquisicion
        self._estado = estado
        self._disponibilidad = disponibilidad
        self._seguro = seguro
        self._mantenimientos_programados = mantenimientos_programados
        self.valor = valor

    @property
    def num_inventario(self):
        return self._num_inventario

    @num_inventario.setter
    def num_inventario(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion(
                "El número de inventario es obligatorio."
            )

        if len(valor.strip()) > 30:
            raise ErrorValidacion(
                "El número de inventario no puede superar 30 caracteres."
            )

        self._num_inventario = valor.strip()

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ErrorValidacion(
                "La categoría del equipo es obligatoria."
            )

        if len(valor.strip()) > 50:
            raise ErrorValidacion(
                "La categoría no puede superar 50 caracteres."
            )

        self._categoria = valor.strip()

    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El valor del equipo debe ser numérico."
            )

        if valor < 0:
            raise ErrorValidacion(
                "El valor del equipo no puede ser negativo."
            )

        self._valor = valor

    def to_dict(self):
        return {
            "num_inventario": self._num_inventario,
            "categoria": self._categoria,
            "marca": self._marca,
            "modelo": self._modelo,
            "caracteristicas_tecnicas": self._caracteristicas_tecnicas,
            "fecha_adquisicion": self._fecha_adquisicion,
            "valor": self._valor,
            "estado": self._estado,
            "disponibilidad": self._disponibilidad,
            "seguro": self._seguro,
            "mantenimientos_programados": self._mantenimientos_programados
        }

    def __str__(self):
        return (
            f"{self._num_inventario} | "
            f"{self._categoria} | "
            f"{self._marca or 'Sin marca'} "
            f"{self._modelo or ''}"
        )
