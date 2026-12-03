from models.base_model import BaseModel


class TalentoModel(BaseModel):

    @staticmethod
    def insertar(nombres, apellidos, doc_identidad, fecha_nacimiento,
                 representante, caracteristicas_fisicas, habilidades_especiales,
                 trabajos_previos, disponibilidad, categoria_sindical, cache,
                 ruta_fotografia):
        return BaseModel.ejecutar("sp_InsertarTalento", (
            nombres, apellidos, doc_identidad, fecha_nacimiento,
            representante, caracteristicas_fisicas, habilidades_especiales,
            trabajos_previos, disponibilidad, categoria_sindical, cache,
            ruta_fotografia
        ))

    @staticmethod
    def actualizar(cod_talento, nombres, apellidos, doc_identidad,
                   fecha_nacimiento, representante, caracteristicas_fisicas,
                   habilidades_especiales, trabajos_previos, disponibilidad,
                   categoria_sindical, cache, ruta_fotografia):
        return BaseModel.ejecutar("sp_ActualizarTalento", (
            cod_talento, nombres, apellidos, doc_identidad,
            fecha_nacimiento, representante, caracteristicas_fisicas,
            habilidades_especiales, trabajos_previos, disponibilidad,
            categoria_sindical, cache, ruta_fotografia
        ))

    @staticmethod
    def eliminar(cod_talento):
        return BaseModel.ejecutar("sp_EliminarTalento", (cod_talento,))

    @staticmethod
    def obtener(cod_talento):
        return BaseModel.ejecutar("sp_ObtenerTalento", (cod_talento,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarTalentos")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarTalentos", (texto,))
