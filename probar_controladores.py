
from controllers.produccion_controller import ProduccionController
from controllers.localizacion_controller import LocalizacionController
from controllers.personal_controller import PersonalController
from controllers.equipo_tecnico_controller import EquipoTecnicoController
from controllers.talento_controller import TalentoController
from controllers.escena_controller import EscenaController
from controllers.plan_rodaje_controller import PlanRodajeController


controladores = [
    ("Producciones", ProduccionController()),
    ("Localizaciones", LocalizacionController()),
    ("Personal", PersonalController()),
    ("Equipos técnicos", EquipoTecnicoController()),
    ("Talentos", TalentoController()),
    ("Escenas", EscenaController()),
    ("Planes de rodaje", PlanRodajeController())
]

print("\n========== PRUEBA DE CONTROLADORES ==========")

for nombre, controlador in controladores:
    resultado = controlador.listar()

    print(f"\n{nombre}")
    print("Estado:", "CORRECTO" if resultado["exito"] else "FALLIDO")
    print("Registros:", len(resultado.get("datos", [])))

    if not resultado["exito"]:
        print("Mensaje:", resultado.get("mensaje"))

print("\n========== FIN DE LAS PRUEBAS ==========")
