from models.base_model import BaseModel


class EscenaModel(BaseModel):

    @staticmethod
    def insertar(num_escena, cod_produccion, cod_localizacion,
                 guion_asociado, descripcion, personajes_involucrados,
                 tiempo_estimado, complejidad_tecnica,
                 necesidades_especiales, estado):
        return BaseModel.ejecutar("sp_InsertarEscena", (
            num_escena, cod_produccion, cod_localizacion,
            guion_asociado, descripcion, personajes_involucrados,
            tiempo_estimado, complejidad_tecnica,
            necesidades_especiales, estado
        ))

    @staticmethod
    def actualizar(id_escena, num_escena, cod_produccion,
                   cod_localizacion, guion_asociado, descripcion,
                   personajes_involucrados, tiempo_estimado,
                   complejidad_tecnica, necesidades_especiales, estado):
        return BaseModel.ejecutar("sp_ActualizarEscena", (
            id_escena, num_escena, cod_produccion,
            cod_localizacion, guion_asociado, descripcion,
            personajes_involucrados, tiempo_estimado,
            complejidad_tecnica, necesidades_especiales, estado
        ))

    @staticmethod
    def eliminar(id_escena):
        return BaseModel.ejecutar("sp_EliminarEscena", (id_escena,))

    @staticmethod
    def obtener(id_escena):
        return BaseModel.ejecutar("sp_ObtenerEscena", (id_escena,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarEscenas")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarEscenas", (texto,))
