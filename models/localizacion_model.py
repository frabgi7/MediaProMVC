from models.base_model import BaseModel


class LocalizacionModel(BaseModel):

    @staticmethod
    def insertar(nombre, direccion, coordenadas, tipo, propietario,
                 caracteristicas, permisos_necesarios, costo,
                 limitaciones_uso, facilidades, accesibilidad):
        return BaseModel.ejecutar("sp_InsertarLocalizacion", (
            nombre, direccion, coordenadas, tipo, propietario,
            caracteristicas, permisos_necesarios, costo,
            limitaciones_uso, facilidades, accesibilidad
        ))

    @staticmethod
    def actualizar(cod_localizacion, nombre, direccion, coordenadas, tipo,
                   propietario, caracteristicas, permisos_necesarios, costo,
                   limitaciones_uso, facilidades, accesibilidad):
        return BaseModel.ejecutar("sp_ActualizarLocalizacion", (
            cod_localizacion, nombre, direccion, coordenadas, tipo,
            propietario, caracteristicas, permisos_necesarios, costo,
            limitaciones_uso, facilidades, accesibilidad
        ))

    @staticmethod
    def eliminar(cod_localizacion):
        return BaseModel.ejecutar("sp_EliminarLocalizacion", (cod_localizacion,))

    @staticmethod
    def obtener(cod_localizacion):
        return BaseModel.ejecutar("sp_ObtenerLocalizacion", (cod_localizacion,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarLocalizaciones")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarLocalizaciones", (texto,))
