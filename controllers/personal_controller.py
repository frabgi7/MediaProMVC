
from controllers.base_controller import BaseController
from models.personal_model import PersonalModel


class PersonalController(BaseController):
    modelo = PersonalModel
    nombre_entidad = "personal"
