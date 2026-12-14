
from controllers.base_controller import BaseController
from models.produccion_model import ProduccionModel


class ProduccionController(BaseController):

    modelo = ProduccionModel
    nombre_entidad = "producción"
