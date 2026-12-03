
from models.base_entity import BaseEntity


class PlanRodaje(BaseEntity):

    def __init__(
        self,
        cod_produccion,
        cod_localizacion,
        dia_rodaje,
        fecha,
        horario_inicio=None,
        horario_fin=None,
        escenas_programadas=None
    ):
        super().__init__()

        self.cod_produccion = cod_produccion
        self.cod_localizacion = cod_localizacion
        self.dia_rodaje = dia_rodaje
        self._fecha = fecha
        self._horario_inicio = horario_inicio
        self._horario_fin = horario_fin
        self._escenas_programadas = escenas_programadas

    @property
    def cod_produccion(self):
        return self._cod_produccion

    @cod_produccion.setter
    def cod_produccion(self, valor):
        if int(valor) <= 0:
            raise ValueError("Debe indicar una producción válida.")
        self._cod_produccion = int(valor)

    @property
    def cod_localizacion(self):
        return self._cod_localizacion

    @cod_localizacion.setter
    def cod_localizacion(self, valor):
        if int(valor) <= 0:
            raise ValueError("Debe indicar una localización válida.")
        self._cod_localizacion = int(valor)

    @property
    def dia_rodaje(self):
        return self._dia_rodaje

    @dia_rodaje.setter
    def dia_rodaje(self, valor):
        if int(valor) <= 0:
            raise ValueError("El día de rodaje debe ser mayor que cero.")
        self._dia_rodaje = int(valor)

    def to_dict(self):
        return {
            "cod_produccion": self._cod_produccion,
            "cod_localizacion": self._cod_localizacion,
            "dia_rodaje": self._dia_rodaje,
            "fecha": self._fecha,
            "horario_inicio": self._horario_inicio,
            "horario_fin": self._horario_fin,
            "escenas_programadas": self._escenas_programadas
        }

    def __str__(self):
        return (
            f"Rodaje día {self._dia_rodaje} | "
            f"Producción: {self._cod_produccion} | "
            f"Localización: {self._cod_localizacion} | "
            f"Fecha: {self._fecha}"
        )
