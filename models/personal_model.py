from models.base_model import BaseModel


class PersonalModel(BaseModel):

    @staticmethod
    def insertar(nombres, apellidos, especialidad, experiencia_previa,
                 portfolio, disponibilidad, tarifa_diaria, contacto):
        return BaseModel.ejecutar("sp_InsertarPersonal", (
            nombres, apellidos, especialidad, experiencia_previa,
            portfolio, disponibilidad, tarifa_diaria, contacto
        ))

    @staticmethod
    def actualizar(cod_personal, nombres, apellidos, especialidad,
                   experiencia_previa, portfolio, disponibilidad,
                   tarifa_diaria, contacto):
        return BaseModel.ejecutar("sp_ActualizarPersonal", (
            cod_personal, nombres, apellidos, especialidad,
            experiencia_previa, portfolio, disponibilidad,
            tarifa_diaria, contacto
        ))

    @staticmethod
    def eliminar(cod_personal):
        return BaseModel.ejecutar("sp_EliminarPersonal", (cod_personal,))

    @staticmethod
    def obtener(cod_personal):
        return BaseModel.ejecutar("sp_ObtenerPersonal", (cod_personal,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarPersonal")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarPersonal", (texto,))
