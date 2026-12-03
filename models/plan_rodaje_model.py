from models.base_model import BaseModel


class PlanRodajeModel(BaseModel):

    @staticmethod
    def insertar(cod_produccion, cod_localizacion, dia_rodaje, fecha,
                 horario_inicio, horario_fin, escenas_programadas,
                 personajes_requeridos, equipo_tecnico_asignado,
                 equipamiento_necesario, requerimientos_especiales,
                 plan_contingencia):
        return BaseModel.ejecutar("sp_InsertarPlanRodaje", (
            cod_produccion, cod_localizacion, dia_rodaje, fecha,
            horario_inicio, horario_fin, escenas_programadas,
            personajes_requeridos, equipo_tecnico_asignado,
            equipamiento_necesario, requerimientos_especiales,
            plan_contingencia
        ))

    @staticmethod
    def actualizar(cod_plan, cod_produccion, cod_localizacion, dia_rodaje,
                   fecha, horario_inicio, horario_fin, escenas_programadas,
                   personajes_requeridos, equipo_tecnico_asignado,
                   equipamiento_necesario, requerimientos_especiales,
                   plan_contingencia):
        return BaseModel.ejecutar("sp_ActualizarPlanRodaje", (
            cod_plan, cod_produccion, cod_localizacion, dia_rodaje,
            fecha, horario_inicio, horario_fin, escenas_programadas,
            personajes_requeridos, equipo_tecnico_asignado,
            equipamiento_necesario, requerimientos_especiales,
            plan_contingencia
        ))

    @staticmethod
    def eliminar(cod_plan):
        return BaseModel.ejecutar("sp_EliminarPlanRodaje", (cod_plan,))

    @staticmethod
    def obtener(cod_plan):
        return BaseModel.ejecutar("sp_ObtenerPlanRodaje", (cod_plan,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarPlanesRodaje")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarPlanesRodaje", (texto,))
