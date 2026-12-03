
from controllers.base_controller import BaseController
from models.talento_model import TalentoModel


class TalentoController(BaseController):
    modelo = TalentoModel
    nombre_entidad = "talento"
