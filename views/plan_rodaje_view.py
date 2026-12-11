
import tkinter as tk
from tkinter import ttk
from datetime import datetime

from views.base_view import BaseView
from controllers.plan_rodaje_controller import PlanRodajeController
from controllers.produccion_controller import ProduccionController
from controllers.localizacion_controller import LocalizacionController


class PlanRodajeView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Planes de rodaje")

        self.controller = PlanRodajeController()
        self.produccion_controller = ProduccionController()
        self.localizacion_controller = LocalizacionController()

        self.producciones = {}
        self.localizaciones = {}

        self.variables = {
            "dia_rodaje": tk.StringVar(),
            "fecha": tk.StringVar(),
            "horario_inicio": tk.StringVar(),
            "horario_fin": tk.StringVar(),
            "escenas_programadas": tk.StringVar()
        }

        self.text_widgets = {}

        self.crear_interfaz()
        self.cargar_comboboxes()
        self.listar_registros()

    def crear_interfaz(self):

        encabezado = ttk.Label(
            self.frame,
            text="GESTIÓN DE PLANES DE RODAJE",
            font=("Arial", 16, "bold")
        )
        encabezado.pack(anchor="w", pady=(0, 12))

        formulario = ttk.LabelFrame(
            self.frame,
            text="Información del plan de rodaje",
            padding=10
        )
        formulario.pack(fill="x", pady=5)

        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        ttk.Label(
            formulario,
            text="Producción:"
        ).grid(row=0, column=0, sticky="w", padx=5, pady=5)

        self.combo_produccion = ttk.Combobox(
            formulario,
            state="readonly",
            width=35
        )
        self.combo_produccion.grid(
            row=0, column=1, sticky="ew", padx=5, pady=5
        )

        ttk.Label(
            formulario,
            text="Localización:"
        ).grid(row=0, column=2, sticky="w", padx=5, pady=5)

        self.combo_localizacion = ttk.Combobox(
            formulario,
            state="readonly",
            width=35
        )
        self.combo_localizacion.grid(
            row=0, column=3, sticky="ew", padx=5, pady=5
        )

        campos = [
            ("Día de rodaje:", "dia_rodaje"),
            ("Fecha (AAAA-MM-DD):", "fecha"),
            ("Horario inicio (HH:MM):", "horario_inicio"),
            ("Horario fin (HH:MM):", "horario_fin"),
            ("Escenas programadas:", "escenas_programadas")
        ]

        for indice, (etiqueta, campo) in enumerate(campos, start=1):

            fila = indice

            ttk.Label(
                formulario,
                text=etiqueta
            ).grid(
                row=fila, column=0,
                sticky="w", padx=5, pady=5
            )

            entrada = ttk.Entry(
                formulario,
                textvariable=self.variables[campo],
                width=38
            )
            entrada.grid(
                row=fila, column=1,
                sticky="ew", padx=5, pady=5
            )

        campos_texto = [
            ("Personajes requeridos:", "personajes_requeridos"),
            ("Equipo técnico asignado:", "equipo_tecnico_asignado"),
            ("Equipamiento necesario:", "equipamiento_necesario"),
            ("Requerimientos especiales:", "requerimientos_especiales"),
            ("Plan de contingencia:", "plan_contingencia")
        ]

        for indice, (etiqueta, campo) in enumerate(campos_texto, start=1):

            fila = indice

            ttk.Label(
                formulario,
                text=etiqueta
            ).grid(
                row=fila, column=2,
                sticky="nw", padx=5, pady=5
            )

            texto = tk.Text(
                formulario,
                width=38,
                height=2,
                wrap="word"
            )
            texto.grid(
                row=fila, column=3,
                sticky="ew", padx=5, pady=5
            )

            self.text_widgets[campo] = texto

        botones = ttk.Frame(self.frame)
        botones.pack(fill="x", pady=10)

        ttk.Button(
            botones,
            text="Crear",
            command=self.crear
        ).pack(side="left", padx=4)

        ttk.Button(
            botones,
            text="Actualizar",
            command=self.actualizar
        ).pack(side="left", padx=4)

        ttk.Button(
            botones,
            text="Eliminar",
            command=self.eliminar
        ).pack(side="left", padx=4)

        ttk.Button(
            botones,
            text="Limpiar",
            command=self.limpiar_formulario
        ).pack(side="left", padx=4)

        ttk.Button(
            botones,
            text="Listar",
            command=self.listar_registros
        ).pack(side="left", padx=4)

        busqueda = ttk.LabelFrame(
            self.frame,
            text="Buscar planes de rodaje",
            padding=8
        )
        busqueda.pack(fill="x", pady=5)

        self.entrada_busqueda = ttk.Entry(busqueda)
        self.entrada_busqueda.pack(
            side="left", fill="x", expand=True, padx=5
        )

        ttk.Button(
            busqueda,
            text="Buscar",
            command=self.buscar
        ).pack(side="left", padx=5)

        ttk.Button(
            busqueda,
            text="Mostrar todos",
            command=self.listar_registros
        ).pack(side="left", padx=5)

        tabla_frame = ttk.LabelFrame(
            self.frame,
            text="Registros de planes de rodaje",
            padding=5
        )
        tabla_frame.pack(fill="both", expand=True, pady=5)

        columnas = (
            "cod_plan",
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
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            height=9
        )

        encabezados = {
            "cod_plan": "Código plan",
            "cod_produccion": "Código producción",
            "cod_localizacion": "Código localización",
            "dia_rodaje": "Día rodaje",
            "fecha": "Fecha",
            "horario_inicio": "Inicio",
            "horario_fin": "Fin",
            "escenas_programadas": "Escenas",
            "personajes_requeridos": "Personajes",
            "equipo_tecnico_asignado": "Equipo técnico",
            "equipamiento_necesario": "Equipamiento",
            "requerimientos_especiales": "Requerimientos",
            "plan_contingencia": "Contingencia"
        }

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=encabezados[columna]
            )
            self.tabla.column(
                columna,
                width=125,
                minwidth=100,
                anchor="center"
            )

        scroll_y = ttk.Scrollbar(
            tabla_frame,
            orient="vertical",
            command=self.tabla.yview
        )

        scroll_x = ttk.Scrollbar(
            tabla_frame,
            orient="horizontal",
            command=self.tabla.xview
        )

        self.tabla.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_registro
        )

    def cargar_comboboxes(self):

        resultado_producciones = self.produccion_controller.listar()

        if resultado_producciones.get("exito"):
            for registro in resultado_producciones.get("datos", []):
                codigo = registro.get("cod_produccion")
                titulo = registro.get("titulo", "Sin título")

                if codigo is not None:
                    etiqueta = f"{codigo} - {titulo}"
                    self.producciones[etiqueta] = codigo

        self.combo_produccion["values"] = list(
            self.producciones.keys()
        )

        resultado_localizaciones = self.localizacion_controller.listar()

        if resultado_localizaciones.get("exito"):
            for registro in resultado_localizaciones.get("datos", []):
                codigo = registro.get("cod_localizacion")
                nombre = registro.get("nombre", "Sin nombre")

                if codigo is not None:
                    etiqueta = f"{codigo} - {nombre}"
                    self.localizaciones[etiqueta] = codigo

        self.combo_localizacion["values"] = list(
            self.localizaciones.keys()
        )

    def obtener_datos_formulario(self):

        produccion = self.combo_produccion.get()
        localizacion = self.combo_localizacion.get()

        if produccion not in self.producciones:
            raise ValueError("Debes seleccionar una producción.")

        if localizacion not in self.localizaciones:
            raise ValueError("Debes seleccionar una localización.")

        dia = self.variables["dia_rodaje"].get().strip()
        fecha = self.variables["fecha"].get().strip()

        if not dia.isdigit() or int(dia) <= 0:
            raise ValueError(
                "El día de rodaje debe ser un número mayor que cero."
            )

        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            raise ValueError(
                "La fecha debe tener el formato AAAA-MM-DD."
            )

        hora_inicio = self.variables["horario_inicio"].get().strip()
        hora_fin = self.variables["horario_fin"].get().strip()

        if hora_inicio:
            hora_inicio = self.validar_hora(hora_inicio)

        if hora_fin:
            hora_fin = self.validar_hora(hora_fin)

        escenas = self.variables["escenas_programadas"].get().strip()

        if len(escenas) > 100:
            raise ValueError(
                "El campo escenas programadas no puede superar 100 caracteres."
            )

        textos = {}

        for campo, widget in self.text_widgets.items():
            contenido = widget.get("1.0", "end-1c").strip()
            textos[campo] = contenido if contenido else None

        return (
            self.producciones[produccion],
            self.localizaciones[localizacion],
            int(dia),
            fecha,
            hora_inicio if hora_inicio else None,
            hora_fin if hora_fin else None,
            escenas if escenas else None,
            textos["personajes_requeridos"],
            textos["equipo_tecnico_asignado"],
            textos["equipamiento_necesario"],
            textos["requerimientos_especiales"],
            textos["plan_contingencia"]
        )

    @staticmethod
    def validar_hora(hora):

        formatos = ("%H:%M", "%H:%M:%S")

        for formato in formatos:
            try:
                valor = datetime.strptime(hora, formato)
                return valor.strftime("%H:%M:%S")
            except ValueError:
                continue

        raise ValueError(
            "Las horas deben tener el formato HH:MM o HH:MM:SS."
        )

    def crear(self):

        try:
            parametros = self.obtener_datos_formulario()
            resultado = self.controller.insertar(*parametros)

            if resultado.get("exito"):
                self.mostrar_mensaje(
                    "Éxito",
                    "El plan de rodaje se creó correctamente."
                )
                self.limpiar_formulario()
                self.listar_registros()
            else:
                self.mostrar_error(
                    "Error",
                    resultado.get("mensaje", "No se pudo crear el plan.")
                )

        except ValueError as error:
            self.mostrar_advertencia("Validación", str(error))
        except Exception as error:
            self.mostrar_error("Error", str(error))

    def actualizar(self):

        seleccionado = self.tabla.selection()

        if not seleccionado:
            self.mostrar_advertencia(
                "Atención",
                "Selecciona un plan de rodaje de la tabla."
            )
            return

        try:
            cod_plan = int(self.tabla.item(seleccionado[0], "values")[0])
            parametros = self.obtener_datos_formulario()

            resultado = self.controller.actualizar(
                cod_plan,
                *parametros
            )

            if resultado.get("exito"):
                self.mostrar_mensaje(
                    "Éxito",
                    "El plan de rodaje se actualizó correctamente."
                )
                self.limpiar_formulario()
                self.listar_registros()
            else:
                self.mostrar_error(
                    "Error",
                    resultado.get("mensaje", "No se pudo actualizar el plan.")
                )

        except ValueError as error:
            self.mostrar_advertencia("Validación", str(error))
        except Exception as error:
            self.mostrar_error("Error", str(error))

    def eliminar(self):

        seleccionado = self.tabla.selection()

        if not seleccionado:
            self.mostrar_advertencia(
                "Atención",
                "Selecciona el plan de rodaje que deseas eliminar."
            )
            return

        cod_plan = int(self.tabla.item(seleccionado[0], "values")[0])

        if not self.confirmar(
            "Confirmar eliminación",
            f"¿Deseas eliminar el plan de rodaje {cod_plan}?"
        ):
            return

        resultado = self.controller.eliminar(cod_plan)

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Éxito",
                "El plan de rodaje se eliminó correctamente."
            )
            self.limpiar_formulario()
            self.listar_registros()
        else:
            self.mostrar_error(
                "Error",
                resultado.get("mensaje", "No se pudo eliminar el plan.")
            )

    def listar_registros(self):

        resultado = self.controller.listar()

        if not resultado.get("exito"):
            self.mostrar_error(
                "Error",
                resultado.get("mensaje", "No se pudieron cargar los planes.")
            )
            return

        self.mostrar_registros(resultado.get("datos", []))

    def buscar(self):

        texto = self.entrada_busqueda.get().strip()

        if not texto:
            self.mostrar_advertencia(
                "Atención",
                "Escribe un dato para realizar la búsqueda."
            )
            return

        resultado = self.controller.buscar(texto)
        registros = resultado.get("datos", []) if resultado.get("exito") else []

        if texto.isdigit():
            resultado_id = self.controller.obtener(int(texto))

            if resultado_id.get("exito"):
                registros_id = resultado_id.get("datos", [])
                encontrados = {
                    registro["cod_plan"]: registro
                    for registro in registros
                    if "cod_plan" in registro
                }

                for registro in registros_id:
                    if "cod_plan" in registro:
                        encontrados[registro["cod_plan"]] = registro

                registros = list(encontrados.values())

        self.mostrar_registros(registros)

        if not registros:
            self.mostrar_advertencia(
                "Búsqueda",
                "No se encontraron planes de rodaje."
            )

    def mostrar_registros(self, registros):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        columnas = (
            "cod_plan",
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
        )

        for registro in registros:
            valores = []

            for campo in columnas:
                valor = registro.get(campo)

                if valor is None:
                    valor = ""

                valores.append(str(valor))

            self.tabla.insert(
                "",
                "end",
                values=valores
            )

    def seleccionar_registro(self, evento=None):

        seleccionado = self.tabla.selection()

        if not seleccionado:
            return

        cod_plan = int(
            self.tabla.item(seleccionado[0], "values")[0]
        )

        resultado = self.controller.obtener(cod_plan)

        if not resultado.get("exito") or not resultado.get("datos"):
            self.mostrar_error(
                "Error",
                "No fue posible recuperar el plan seleccionado."
            )
            return

        registro = resultado["datos"][0]

        self.limpiar_campos()

        cod_produccion = registro.get("cod_produccion")
        cod_localizacion = registro.get("cod_localizacion")

        for etiqueta, codigo in self.producciones.items():
            if codigo == cod_produccion:
                self.combo_produccion.set(etiqueta)
                break

        for etiqueta, codigo in self.localizaciones.items():
            if codigo == cod_localizacion:
                self.combo_localizacion.set(etiqueta)
                break

        for campo in self.variables:
            valor = registro.get(campo)

            if valor is not None:
                self.variables[campo].set(str(valor))

        for campo, widget in self.text_widgets.items():
            valor = registro.get(campo)

            if valor is not None:
                widget.insert("1.0", str(valor))

    def limpiar_campos(self):

        for variable in self.variables.values():
            variable.set("")

        self.combo_produccion.set("")
        self.combo_localizacion.set("")

        for widget in self.text_widgets.values():
            widget.delete("1.0", "end")

    def limpiar_formulario(self):

        self.limpiar_campos()
        self.entrada_busqueda.delete(0, "end")

        for elemento in self.tabla.selection():
            self.tabla.selection_remove(elemento)
