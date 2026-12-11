def __init__(self, parent):
    super().__init__(parent, "Talentos")

    self.controller = TalentoController()
    self.variables = {}

    # Variable interna para almacenar la ruta de la fotografía.
    # No crea un campo adicional visible en el formulario.
    self.variables["ruta_fotografia"] = tk.StringVar()

    self.codigo_seleccionado = None
    self.ruta_imagen_seleccionada = None
    self.imagen_preview = None

    self.directorio_proyecto = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    self.directorio_imagenes = os.path.join(
        self.directorio_proyecto,
        "imagenes"
    )

    os.makedirs(self.directorio_imagenes, exist_ok=True)

    self.campos = [
        ("Nombres", "nombres"),
        ("Apellidos", "apellidos"),
        ("Documento de identidad", "doc_identidad"),
        ("Fecha de nacimiento (AAAA-MM-DD)", "fecha_nacimiento"),
        ("Representante", "representante"),
        ("Características físicas", "caracteristicas_fisicas"),
        ("Habilidades especiales", "habilidades_especiales"),
        ("Trabajos previos", "trabajos_previos"),
        ("Disponibilidad", "disponibilidad"),
        ("Categoría sindical", "categoria_sindical"),
        ("Caché", "cache")
    ]

    self.crear_interfaz()
    self.listar()