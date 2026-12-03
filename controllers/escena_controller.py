
from controllers.base_controller import BaseController
from models.escena_model import EscenaModel


class EscenaController(BaseController):
    modelo = EscenaModel
    nombre_entidad = "escena"
