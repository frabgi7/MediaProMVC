
from models.base_model import BaseModel


class EquipoTecnicoModel(BaseModel):

    @staticmethod
    def insertar(num_inventario, categoria, marca, modelo,
                 caracteristicas_tecnicas, fecha_adquisicion, valor,
                 estado, disponibilidad, seguro, mantenimientos_programados):

        return BaseModel.ejecutar("sp_InsertarEquipo", (
            num_inventario, categoria, marca, modelo,
            caracteristicas_tecnicas, fecha_adquisicion, valor,
            estado, disponibilidad, seguro, mantenimientos_programados
        ))

    @staticmethod
    def actualizar(num_inventario, categoria, marca, modelo,
                   caracteristicas_tecnicas, fecha_adquisicion, valor,
                   estado, disponibilidad, seguro, mantenimientos_programados):

        return BaseModel.ejecutar("sp_ActualizarEquipo", (
            num_inventario, categoria, marca, modelo,
            caracteristicas_tecnicas, fecha_adquisicion, valor,
            estado, disponibilidad, seguro, mantenimientos_programados
        ))

    @staticmethod
    def eliminar(num_inventario):
        return BaseModel.ejecutar(
            "sp_EliminarEquipo", (num_inventario,)
        )

    @staticmethod
    def obtener(num_inventario):
        return BaseModel.ejecutar(
            "sp_ObtenerEquipo", (num_inventario,)
        )

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarEquipos")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarEquipos", (texto,))
