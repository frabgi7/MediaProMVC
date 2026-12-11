
from models.base_entity import BaseEntity
from utils.exceptions import ErrorValidacion


class PlanRodaje(BaseEntity):

    def __init__(
        self,
        cod_produccion,
        cod_localizacion,
        dia_rodaje,
        fecha,
        horario_inicio=None,
        horario_fin=None,
        escenas_programadas=None,
        personajes_requeridos=None,
        equipo_tecnico_asignado=None,
        equipamiento_necesario=None,
        requerimientos_especiales=None,
        plan_contingencia=None,
        identificador=None
    ):
        super().__init__(identificador)

        self.cod_produccion = cod_produccion
        self.cod_localizacion = cod_localizacion
        self.dia_rodaje = dia_rodaje
        self._fecha = fecha
        self._horario_inicio = horario_inicio
        self._horario_fin = horario_fin
        self._escenas_programadas = escenas_programadas
        self._personajes_requeridos = personajes_requeridos
        self._equipo_tecnico_asignado = equipo_tecnico_asignado
        self._equipamiento_necesario = equipamiento_necesario
        self._requerimientos_especiales = requerimientos_especiales
        self._plan_contingencia = plan_contingencia

    @property
    def cod_produccion(self):
        return self._cod_produccion

    @cod_produccion.setter
    def cod_produccion(self, valor):
        try:
            valor = int(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El código de producción debe ser un número entero."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "Debe indicar una producción válida."
            )

        self._cod_produccion = valor

    @property
    def cod_localizacion(self):
        return self._cod_localizacion

    @cod_localizacion.setter
    def cod_localizacion(self, valor):
        try:
            valor = int(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El código de localización debe ser un número entero."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "Debe indicar una localización válida."
            )

        self._cod_localizacion = valor

    @property
    def dia_rodaje(self):
        return self._dia_rodaje

    @dia_rodaje.setter
    def dia_rodaje(self, valor):
        try:
            valor = int(valor)
        except (ValueError, TypeError):
            raise ErrorValidacion(
                "El día de rodaje debe ser un número entero."
            )

        if valor <= 0:
            raise ErrorValidacion(
                "El día de rodaje debe ser mayor que cero."
            )

        self._dia_rodaje = valor

    def to_dict(self):
        return {
            "identificador": self.identificador,
            "cod_produccion": self._cod_produccion,
            "cod_localizacion": self._cod_localizacion,
            "dia_rodaje": self._dia_rodaje,
            "fecha": self._fecha,
            "horario_inicio": self._horario_inicio,
            "horario_fin": self._horario_fin,
            "escenas_programadas": self._escenas_programadas,
            "personajes_requeridos": self._personajes_requeridos,
            "equipo_tecnico_asignado": self._equipo_tecnico_asignado,
            "equipamiento_necesario": self._equipamiento_necesario,
            "requerimientos_especiales": self._requerimientos_especiales,
            "plan_contingencia": self._plan_contingencia
        }

    def __str__(self):
        return (
            f"Rodaje día {self._dia_rodaje} | "
            f"Producción: {self._cod_produccion} | "
            f"Localización: {self._cod_localizacion} | "
            f"Fecha: {self._fecha}"
        )
