from models.database import Database


class BaseModel:
    """Clase base para centralizar el acceso de los modelos a los procedimientos almacenados."""

    def __init__(self, datos=None):
        self._datos = datos or {}

    @property
    def datos(self):
        return self._datos

    def obtener_dato(self, campo, defecto=None):
        return self._datos.get(campo, defecto)

    def to_dict(self):
        return self._datos.copy()

    @staticmethod
    def ejecutar(procedimiento, parametros=()):
        return Database.ejecutar_procedimiento(procedimiento, parametros)
