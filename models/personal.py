
from models.base_entity import BaseEntity


class Personal(BaseEntity):

    def __init__(
        self,
        nombres,
        apellidos,
        especialidad=None,
        experiencia_previa=None,
        disponibilidad=None,
        tarifa_diaria=0
    ):
        super().__init__()

        self.nombres = nombres
        self.apellidos = apellidos
        self._especialidad = especialidad
        self._experiencia_previa = experiencia_previa
        self._disponibilidad = disponibilidad
        self.tarifa_diaria = tarifa_diaria

    @property
    def nombres(self):
        return self._nombres

    @nombres.setter
    def nombres(self, valor):
        if not valor or not valor.strip():
            raise ValueError("Los nombres son obligatorios.")
        self._nombres = valor.strip()

    @property
    def apellidos(self):
        return self._apellidos

    @apellidos.setter
    def apellidos(self, valor):
        if not valor or not valor.strip():
            raise ValueError("Los apellidos son obligatorios.")
        self._apellidos = valor.strip()

    @property
    def tarifa_diaria(self):
        return self._tarifa_diaria

    @tarifa_diaria.setter
    def tarifa_diaria(self, valor):
        if float(valor) < 0:
            raise ValueError("La tarifa diaria no puede ser negativa.")
        self._tarifa_diaria = float(valor)

    def to_dict(self):
        return {
            "nombres": self._nombres,
            "apellidos": self._apellidos,
            "especialidad": self._especialidad,
            "experiencia_previa": self._experiencia_previa,
            "disponibilidad": self._disponibilidad,
            "tarifa_diaria": self._tarifa_diaria
        }

    def __str__(self):
        return (
            f"{self._nombres} {self._apellidos} | "
            f"{self._especialidad or 'Sin especialidad'}"
        )
