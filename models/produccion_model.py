from models.base_model import BaseModel


class ProduccionModel(BaseModel):

    @staticmethod
    def insertar(titulo, tipo, genero, cliente_financiador, director,
                 productor_ejecutivo, presupuesto, fecha_inicio, duracion,
                 etapa, estado):
        return BaseModel.ejecutar("sp_InsertarProduccion", (
            titulo, tipo, genero, cliente_financiador, director,
            productor_ejecutivo, presupuesto, fecha_inicio, duracion,
            etapa, estado
        ))

    @staticmethod
    def actualizar(cod_produccion, titulo, tipo, genero, cliente, director,
                   productor, presupuesto, fecha, duracion, etapa, estado):
        return BaseModel.ejecutar("sp_ActualizarProduccion", (
            cod_produccion, titulo, tipo, genero, cliente, director,
            productor, presupuesto, fecha, duracion, etapa, estado
        ))

    @staticmethod
    def eliminar(cod_produccion):
        return BaseModel.ejecutar("sp_EliminarProduccion", (cod_produccion,))

    @staticmethod
    def obtener(cod_produccion):
        return BaseModel.ejecutar("sp_ObtenerProduccion", (cod_produccion,))

    @staticmethod
    def listar():
        return BaseModel.ejecutar("sp_ListarProducciones")

    @staticmethod
    def buscar(texto):
        return BaseModel.ejecutar("sp_BuscarProducciones", (texto,))
