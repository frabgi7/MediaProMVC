
from models.base_entity import BaseEntity

from models.produccion import Produccion
from models.personal import Personal
from models.localizacion import Localizacion
from models.equipo_tecnico import EquipoTecnico
from models.talento import Talento
from models.escena import Escena
from models.plan_rodaje import PlanRodaje


entidades = [
    Produccion("El proyecto", "pelicula", 5000000),
    Personal("Carlos", "Mendoza", "Director"),
    Localizacion("Estudio Central"),
    EquipoTecnico("EQ-001", "Camara", "ARRI", "Alexa"),
    Talento("Andres", "Parra", "1012345678"),
    Escena(1, 1),
    PlanRodaje(1, 1, 1, "2026-12-03")
]

print("\n========== PRUEBA DE ENTIDADES ==========\n")

for entidad in entidades:
    print("----------------------------------------")
    print("Clase:", type(entidad).__name__)
    print("Hereda de BaseEntity:", isinstance(entidad, BaseEntity))
    print("Datos:", entidad.to_dict())
    print("Representación:", entidad)

print("\n========== PRUEBA FINALIZADA ==========\n")
