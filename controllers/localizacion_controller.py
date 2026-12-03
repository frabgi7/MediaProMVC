
from controllers.base_controller import BaseController
from models.localizacion_model import LocalizacionModel


class LocalizacionController(BaseController):
    modelo = LocalizacionModel
    nombre_entidad = "localización"
