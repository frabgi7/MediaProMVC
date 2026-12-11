
from models.base_entity import BaseEntity
from models.persona import Persona
from models.personal import Personal
from models.talento import Talento
from models.produccion import Produccion
from models.localizacion import Localizacion
from models.equipo_tecnico import EquipoTecnico
from models.escena import Escena
from models.plan_rodaje import PlanRodaje
from utils.exceptions import ErrorValidacion


def comprobar_campos(nombre, entidad, campos):
    datos = entidad.to_dict()

    for campo in campos:
        assert campo in datos, (
            f"Falta el campo '{campo}' en {nombre}."
        )

    print(f"Campos de {nombre}: completos.")
    return datos


def comprobar_validacion(nombre, funcion):
    try:
        funcion()
    except ErrorValidacion:
        print(f"Validación de {nombre}: correcta.")
        return

    raise AssertionError(
        f"La validación de {nombre} no rechazó el dato inválido."
    )


print("\n========== PRUEBA INTEGRAL DE ENTIDADES ==========\n")


# 1. CREACIÓN DE LAS SIETE ENTIDADES

personal = Personal(
    "Carlos", "Mendoza",
    especialidad="Director",
    experiencia_previa="10 años",
    portfolio="portfolio_carlos.pdf",
    disponibilidad="Completa",
    tarifa_diaria=250000,
    contacto="carlos@example.com"
)

talento = Talento(
    "Andres", "Parra", "1012345678",
    representante="Agencia XYZ",
    disponibilidad="Completa",
    cache=500000,
    ruta_fotografia="imagenes/andres.jpg",
    fecha_nacimiento="1995-05-10",
    caracteristicas_fisicas="Estatura media",
    habilidades_especiales="Canto",
    trabajos_previos="Serie audiovisual",
    categoria_sindical="Afiliado"
)

produccion = Produccion(
    "Mi película",
    "Cine",
    15000000,
    genero="Drama",
    director="Carlos Mendoza",
    estado="En desarrollo",
    cliente_financiador="Productora XYZ",
    productor_ejecutivo="Ana Pérez",
    fecha_inicio="2026-12-10",
    duracion_estimada="90 minutos",
    etapa_actual="Preproducción"
)

localizacion = Localizacion(
    "Estudio principal",
    costo=500000
)

equipo = EquipoTecnico(
    "EQ-001", "Cámara", "Sony", "FX3",
    "Disponible", True, 8500000
)

escena = Escena(
    1, 1, 1, "Escena inicial", "Media", "pendiente",
    guion_asociado="guion_escena_1.pdf",
    personajes_involucrados="Carlos y Andres",
    tiempo_estimado="00:30:00",
    necesidades_especiales="Iluminación especial"
)

plan = PlanRodaje(
    1, 1, 1, "2026-12-03",
    "08:00", "17:00", "Escenas 1 y 2",
    personajes_requeridos="Carlos y Andres",
    equipo_tecnico_asignado="Director y camarógrafo",
    equipamiento_necesario="Cámara Sony FX3",
    requerimientos_especiales="Iluminación",
    plan_contingencia="Rodaje en interior"
)


entidades = [
    personal,
    talento,
    produccion,
    localizacion,
    equipo,
    escena,
    plan
]


# 2. HERENCIA

for entidad in entidades:
    assert isinstance(entidad, BaseEntity), (
        f"{entidad.__class__.__name__} no hereda de BaseEntity."
    )

assert isinstance(personal, Persona)
assert isinstance(talento, Persona)

print("Herencia de las siete entidades: correcta.")
print("Herencia de Personal y Talento desde Persona: correcta.")


# 3. CAMPOS DE PERSONAL

datos_personal = comprobar_campos(
    "Personal",
    personal,
    [
        "nombres",
        "apellidos",
        "especialidad",
        "experiencia_previa",
        "portfolio",
        "disponibilidad",
        "tarifa_diaria",
        "contacto"
    ]
)

assert datos_personal["especialidad"] == "Director"
assert datos_personal["tarifa_diaria"] == 250000


# 4. CAMPOS DE TALENTO

datos_talento = comprobar_campos(
    "Talento",
    talento,
    [
        "nombres",
        "apellidos",
        "doc_identidad",
        "fecha_nacimiento",
        "representante",
        "caracteristicas_fisicas",
        "habilidades_especiales",
        "trabajos_previos",
        "disponibilidad",
        "categoria_sindical",
        "cache",
        "ruta_fotografia"
    ]
)

assert datos_talento["cache"] == 500000
assert datos_talento["ruta_fotografia"] == "imagenes/andres.jpg"


# 5. CAMPOS DE PRODUCCIÓN

datos_produccion = comprobar_campos(
    "Producción",
    produccion,
    [
        "identificador",
        "titulo",
        "tipo",
        "genero",
        "cliente_financiador",
        "director",
        "productor_ejecutivo",
        "presupuesto_asignado",
        "fecha_inicio",
        "duracion_estimada",
        "etapa_actual",
        "estado"
    ]
)

assert datos_produccion["cliente_financiador"] == "Productora XYZ"
assert datos_produccion["productor_ejecutivo"] == "Ana Pérez"
assert datos_produccion["fecha_inicio"] == "2026-12-10"
assert datos_produccion["duracion_estimada"] == "90 minutos"
assert datos_produccion["etapa_actual"] == "Preproducción"


# 6. CAMPOS DE LOCALIZACIÓN

datos_localizacion = comprobar_campos(
    "Localización",
    localizacion,
    [
        "identificador",
        "nombre",
        "direccion",
        "coordenadas",
        "tipo",
        "propietario",
        "caracteristicas",
        "permisos_necesarios",
        "costo",
        "limitaciones_uso",
        "facilidades",
        "accesibilidad"
    ]
)

assert datos_localizacion["nombre"] == "Estudio principal"
assert datos_localizacion["costo"] == 500000


# 7. CAMPOS DE EQUIPO TÉCNICO

datos_equipo = comprobar_campos(
    "Equipo técnico",
    equipo,
    [
        "num_inventario",
        "categoria",
        "marca",
        "modelo",
        "caracteristicas_tecnicas",
        "fecha_adquisicion",
        "valor",
        "estado",
        "disponibilidad",
        "seguro",
        "mantenimientos_programados"
    ]
)

assert datos_equipo["num_inventario"] == "EQ-001"
assert datos_equipo["marca"] == "Sony"


# 8. CAMPOS DE ESCENA

datos_escena = comprobar_campos(
    "Escena",
    escena,
    [
        "identificador",
        "num_escena",
        "cod_produccion",
        "cod_localizacion",
        "guion_asociado",
        "descripcion",
        "personajes_involucrados",
        "tiempo_estimado",
        "complejidad_tecnica",
        "necesidades_especiales",
        "estado"
    ]
)

assert datos_escena["guion_asociado"] == "guion_escena_1.pdf"
assert datos_escena["personajes_involucrados"] == "Carlos y Andres"
assert datos_escena["necesidades_especiales"] == "Iluminación especial"


# 9. CAMPOS DE PLAN DE RODAJE

datos_plan = comprobar_campos(
    "Plan de rodaje",
    plan,
    [
        "identificador",
        "cod_produccion",
        "cod_localizacion",
        "dia_rodaje",
        "fecha",
        "horario_inicio",
        "horario_fin",
        "escenas_programadas",
        "personajes_requeridos",
        "equipo_tecnico_asignado",
        "equipamiento_necesario",
        "requerimientos_especiales",
        "plan_contingencia"
    ]
)

assert datos_plan["personajes_requeridos"] == "Carlos y Andres"
assert datos_plan["equipamiento_necesario"] == "Cámara Sony FX3"
assert datos_plan["plan_contingencia"] == "Rodaje en interior"


# 10. VALIDACIONES

comprobar_validacion(
    "tarifa negativa de Personal",
    lambda: Personal("Carlos", "Mendoza", tarifa_diaria=-100)
)

comprobar_validacion(
    "caché negativo de Talento",
    lambda: Talento("Andres", "Parra", "1012345678", cache=-100)
)

comprobar_validacion(
    "número de escena inválido",
    lambda: Escena(0, 1)
)

comprobar_validacion(
    "código de producción inválido en PlanRodaje",
    lambda: PlanRodaje(0, 1, 1, "2026-12-03")
)

comprobar_validacion(
    "día de rodaje inválido",
    lambda: PlanRodaje(1, 1, 0, "2026-12-03")
)


# 11. REPRESENTACIÓN DE OBJETOS

print("\n========== REPRESENTACIÓN DE OBJETOS ==========\n")

for entidad in entidades:
    print(entidad)


# 12. RESULTADOS FINALES

print("\n========== RESULTADO DE CONVERSIONES ==========\n")

for nombre, datos in [
    ("Personal", datos_personal),
    ("Talento", datos_talento),
    ("Producción", datos_produccion),
    ("Localización", datos_localizacion),
    ("Equipo técnico", datos_equipo),
    ("Escena", datos_escena),
    ("Plan de rodaje", datos_plan)
]:
    print(f"{nombre}: {len(datos)} campos.")

print("\nConversión de las siete entidades a diccionario: correcta.")
print("\n========== TODAS LAS PRUEBAS FINALIZARON CORRECTAMENTE ==========")
