
import tkinter as tk
from tkinter import ttk

from views.produccion_view import ProduccionView
from views.localizacion_view import LocalizacionView
from views.personal_view import PersonalView
from views.equipo_tecnico_view import EquipoTecnicoView
from views.talento_view import TalentoView
from views.escena_view import EscenaView
from views.plan_rodaje_view import PlanRodajeView


class MediaProApp:

    def __init__(self, root):
        self.root = root
        self.root.title("MediaPro - Gestión Audiovisual")
        self.root.geometry("1200x750")
        self.root.minsize(1000, 650)

        self.configurar_estilos()
        self.crear_interfaz()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "TNotebook.Tab",
            padding=(15, 8),
            font=("Arial", 10, "bold")
        )

        estilo.configure(
            "Titulo.TLabel",
            font=("Arial", 20, "bold")
        )

    def crear_interfaz(self):

        encabezado = ttk.Frame(self.root, padding=15)
        encabezado.pack(fill="x")

        ttk.Label(
            encabezado,
            text="MEDIAPRO",
            style="Titulo.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            encabezado,
            text="Sistema de Gestión Audiovisual - Imágenes Creativas S.A."
        ).pack(anchor="w", pady=5)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        pestaña_producciones = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_producciones, text="Producciones")
        self.produccion_view = ProduccionView(pestaña_producciones)
        self.produccion_view.mostrar()

        pestaña_localizaciones = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_localizaciones, text="Localizaciones")
        self.localizacion_view = LocalizacionView(pestaña_localizaciones)
        self.localizacion_view.mostrar()

        pestaña_personal = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_personal, text="Personal")
        self.personal_view = PersonalView(pestaña_personal)
        self.personal_view.mostrar()

        pestaña_equipos = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_equipos, text="Equipos técnicos")
        self.equipo_tecnico_view = EquipoTecnicoView(pestaña_equipos)
        self.equipo_tecnico_view.mostrar()

        pestaña_talentos = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_talentos, text="Talentos")
        self.talento_view = TalentoView(pestaña_talentos)
        self.talento_view.mostrar()

        pestaña_escenas = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_escenas, text="Escenas")
        self.escena_view = EscenaView(pestaña_escenas)
        self.escena_view.mostrar()

        pestaña_planes = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_planes, text="Planes de rodaje")
        self.plan_rodaje_view = PlanRodajeView(pestaña_planes)
        self.plan_rodaje_view.mostrar()


def iniciar_aplicacion():
    root = tk.Tk()
    MediaProApp(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()
