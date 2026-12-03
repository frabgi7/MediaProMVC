
from controllers.base_controller import BaseController
from models.plan_rodaje_model import PlanRodajeModel


class PlanRodajeController(BaseController):
    modelo = PlanRodajeModel
    nombre_entidad = "plan de rodaje"
