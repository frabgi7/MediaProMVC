
from controllers.base_controller import BaseController
from models.equipo_tecnico_model import EquipoTecnicoModel


class EquipoTecnicoController(BaseController):
    modelo = EquipoTecnicoModel
    nombre_entidad = "equipo técnico"
