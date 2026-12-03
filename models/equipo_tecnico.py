
from models.base_entity import BaseEntity


class EquipoTecnico(BaseEntity):

    def __init__(
        self,
        num_inventario,
        categoria,
        marca=None,
        modelo=None,
        estado=None,
        disponibilidad=None,
        valor=0
    ):
        super().__init__()

        self.num_inventario = num_inventario
        self.categoria = categoria
        self._marca = marca
        self._modelo = modelo
        self._estado = estado
        self._disponibilidad = disponibilidad
        self.valor = valor

    @property
    def num_inventario(self):
        return self._num_inventario

    @num_inventario.setter
    def num_inventario(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El número de inventario es obligatorio.")
        self._num_inventario = valor.strip()

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, valor):
        if not valor or not valor.strip():
            raise ValueError("La categoría es obligatoria.")
        self._categoria = valor.strip()

    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor):
        if float(valor) < 0:
            raise ValueError("El valor del equipo no puede ser negativo.")
        self._valor = float(valor)

    def to_dict(self):
        return {
            "num_inventario": self._num_inventario,
            "categoria": self._categoria,
            "marca": self._marca,
            "modelo": self._modelo,
            "estado": self._estado,
            "disponibilidad": self._disponibilidad,
            "valor": self._valor
        }

    def __str__(self):
        return (
            f"{self._num_inventario} | "
            f"{self._categoria} | "
            f"{self._marca or 'Sin marca'} {self._modelo or ''}"
        )
