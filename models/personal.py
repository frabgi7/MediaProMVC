
from models.persona import Persona
from utils.exceptions import ErrorValidacion


class Personal(Persona):

    def __init__(
        self,
        nombres,
        apellidos,
        especialidad=None,
        experiencia_previa=None,
        portfolio=None,
        disponibilidad=None,
        tarifa_diaria=0,
        contacto=None,
        identificador=None
    ):
        super().__init__(nombres, apellidos, identificador)

        self._especialidad = especialidad
        self._experiencia_previa = experiencia_previa
        self._portfolio = portfolio
        self._disponibilidad = disponibilidad
        self.tarifa_diaria = tarifa_diaria
        self._contacto = contacto

    @property
    def tarifa_diaria(self):
        return self._tarifa_diaria

    @tarifa_diaria.setter
    def tarifa_diaria(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "La tarifa diaria debe ser numérica."
            )

        if valor < 0:
            raise ErrorValidacion(
                "La tarifa diaria no puede ser negativa."
            )

        self._tarifa_diaria = valor

    def to_dict(self):
        return {
            "nombres": self._nombres,
            "apellidos": self._apellidos,
            "especialidad": self._especialidad,
            "experiencia_previa": self._experiencia_previa,
            "portfolio": self._portfolio,
            "disponibilidad": self._disponibilidad,
            "tarifa_diaria": self._tarifa_diaria,
            "contacto": self._contacto
        }

    def __str__(self):
        return (
            f"{self._nombres} {self._apellidos} | "
            f"{self._especialidad or 'Sin especialidad'}"
        )
