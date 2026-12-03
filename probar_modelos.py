from models.produccion_model import ProduccionModel
from models.localizacion_model import LocalizacionModel
from models.personal_model import PersonalModel
from models.equipo_tecnico_model import EquipoTecnicoModel
from models.talento_model import TalentoModel
from models.escena_model import EscenaModel
from models.plan_rodaje_model import PlanRodajeModel


pruebas = [
    ("Producciones", ProduccionModel.listar),
    ("Localizaciones", LocalizacionModel.listar),
    ("Personal", PersonalModel.listar),
    ("Equipos técnicos", EquipoTecnicoModel.listar),
    ("Talentos", TalentoModel.listar),
    ("Escenas", EscenaModel.listar),
    ("Planes de rodaje", PlanRodajeModel.listar)
]

print("\n========== PRUEBA DE LOS SIETE MODELOS ==========")

for nombre, funcion in pruebas:
    try:
        resultado = funcion()

        print(f"\n{nombre}")
        print("Estado:", "CORRECTO" if resultado["exito"] else "FALLIDO")
        print("Registros:", len(resultado["datos"]))

    except Exception as error:
        print(f"\n{nombre}: ERROR")
        print(error)

print("\n========== FIN DE LAS PRUEBAS ==========")