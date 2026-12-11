
import tkinter as tk
from tkinter import ttk
from datetime import datetime

from views.base_view import BaseView
from controllers.escena_controller import EscenaController
from controllers.produccion_controller import ProduccionController
from controllers.localizacion_controller import LocalizacionController


class EscenaView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Gestión de escenas")

        self.controller = EscenaController()
        self.produccion_controller = ProduccionController()
        self.localizacion_controller = LocalizacionController()

        self.campos = {
            "Número de escena": "num_escena",
            "Guion asociado": "guion_asociado",
            "Descripción": "descripcion",
            "Personajes involucrados": "personajes_involucrados",
            "Tiempo estimado (HH:MM:SS)": "tiempo_estimado",
            "Complejidad técnica": "complejidad_tecnica",
            "Necesidades especiales": "necesidades_especiales",
            "Estado": "estado"
        }

        self.variables = {
            campo: tk.StringVar()
            for campo in self.campos
        }

        self.producciones = {}
        self.localizaciones = {}

        self.crear_interfaz()
        self.cargar_combos()
        self.listar()

    def crear_interfaz(self):

        contenedor = ttk.Frame(self.frame)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="GESTIÓN DE ESCENAS",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))

        formulario = ttk.LabelFrame(
            contenedor,
            text="Información de la escena",
            padding=10
        )
        formulario.pack(fill="x", pady=5)

        ttk.Label(
            formulario,
            text="Producción asociada:"
        ).grid(row=0, column=0, sticky="w", padx=5, pady=6)

        self.produccion_var = tk.StringVar()

        self.combo_produccion = ttk.Combobox(
            formulario,
            textvariable=self.produccion_var,
            state="readonly",
            width=45
        )
        self.combo_produccion.grid(
            row=0, column=1, sticky="ew", padx=5, pady=6
        )

        ttk.Label(
            formulario,
            text="Localización:"
        ).grid(row=0, column=2, sticky="w", padx=5, pady=6)

        self.localizacion_var = tk.StringVar()

        self.combo_localizacion = ttk.Combobox(
            formulario,
            textvariable=self.localizacion_var,
            state="readonly",
            width=45
        )
        self.combo_localizacion.grid(
            row=0, column=3, sticky="ew", padx=5, pady=6
        )

        for indice, (etiqueta, campo) in enumerate(self.campos.items()):
            fila = (indice // 2) + 1
            columna = (indice % 2) * 2

            ttk.Label(
                formulario,
                text=etiqueta + ":"
            ).grid(
                row=fila,
                column=columna,
                sticky="w",
                padx=5,
                pady=6
            )

            ttk.Entry(
                formulario,
                textvariable=self.variables[etiqueta],
                width=45
            ).grid(
                row=fila,
                column=columna + 1,
                sticky="ew",
                padx=5,
                pady=6
            )

        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        botones = ttk.Frame(contenedor)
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
            command=self.listar
        ).pack(side="left", padx=4)

        ttk.Button(
            botones,
            text="Actualizar listas",
            command=self.cargar_combos
        ).pack(side="left", padx=4)

        busqueda = ttk.LabelFrame(
            contenedor,
            text="Buscar escena por ID, número o texto",
            padding=10
        )
        busqueda.pack(fill="x", pady=5)

        self.buscar_var = tk.StringVar()

        ttk.Entry(
            busqueda,
            textvariable=self.buscar_var,
            width=40
        ).pack(side="left", padx=5)

        ttk.Button(
            busqueda,
            text="Buscar",
            command=self.buscar
        ).pack(side="left", padx=5)

        ttk.Button(
            busqueda,
            text="Mostrar todos",
            command=self.listar
        ).pack(side="left", padx=5)

        tabla_frame = ttk.Frame(contenedor)
        tabla_frame.pack(fill="both", expand=True, pady=10)

        columnas = (
            "id_escena",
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
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings"
        )

        encabezados = {
            "id_escena": "ID",
            "num_escena": "Número",
            "cod_produccion": "ID Producción",
            "cod_localizacion": "ID Localización",
            "guion_asociado": "Guion",
            "descripcion": "Descripción",
            "personajes_involucrados": "Personajes",
            "tiempo_estimado": "Tiempo",
            "complejidad_tecnica": "Complejidad",
            "necesidades_especiales": "Necesidades especiales",
            "estado": "Estado"
        }

        anchos = {
            "id_escena": 55,
            "num_escena": 75,
            "cod_produccion": 100,
            "cod_localizacion": 110,
            "guion_asociado": 180,
            "descripcion": 200,
            "personajes_involucrados": 180,
            "tiempo_estimado": 100,
            "complejidad_tecnica": 130,
            "necesidades_especiales": 200,
            "estado": 100
        }

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=encabezados[columna]
            )

            self.tabla.column(
                columna,
                width=anchos[columna],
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

    def procesar_resultado(self, resultado):

        if resultado.get("exito"):
            return resultado.get("datos", [])

        self.mostrar_error(
            "Error",
            resultado.get(
                "mensaje",
                "No fue posible completar la operación."
            )
        )

        return None

    def cargar_combos(self):

        resultado_producciones = self.produccion_controller.listar()

        registros_producciones = self.procesar_resultado(
            resultado_producciones
        )

        if registros_producciones is None:
            return

        self.producciones = {}

        for registro in registros_producciones:
            codigo = registro.get("cod_produccion")
            titulo = registro.get("titulo", "Sin título")

            if codigo is not None:
                etiqueta = f"{codigo} - {titulo}"
                self.producciones[str(codigo)] = etiqueta

        self.combo_produccion["values"] = list(
            self.producciones.values()
        )

        resultado_localizaciones = self.localizacion_controller.listar()

        registros_localizaciones = self.procesar_resultado(
            resultado_localizaciones
        )

        if registros_localizaciones is None:
            return

        self.localizaciones = {}

        for registro in registros_localizaciones:
            codigo = registro.get("cod_localizacion")
            nombre = registro.get("nombre", "Sin nombre")

            if codigo is not None:
                etiqueta = f"{codigo} - {nombre}"
                self.localizaciones[str(codigo)] = etiqueta

        valores_localizaciones = ["Sin localización"]

        valores_localizaciones.extend(
            self.localizaciones.values()
        )

        self.combo_localizacion["values"] = valores_localizaciones

    def obtener_codigo_combo(self, variable, registros):

        seleccion = variable.get().strip()

        if not seleccion:
            return None

        for codigo, etiqueta in registros.items():
            if etiqueta == seleccion:
                return int(codigo)

        return None

    def cargar_tabla(self, registros):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        if not registros:
            return

        columnas = self.tabla["columns"]

        for registro in registros:
            valores = [
                registro.get(columna)
                for columna in columnas
            ]

            self.tabla.insert(
                "",
                "end",
                values=valores
            )

    def listar(self):

        resultado = self.controller.listar()
        registros = self.procesar_resultado(resultado)

        if registros is not None:
            self.cargar_tabla(registros)

    def buscar(self):

        texto = self.buscar_var.get().strip()

        if not texto:
            self.mostrar_advertencia(
                "Búsqueda",
                "Escribe un ID, número o texto para buscar."
            )
            return

        # Buscar por número de escena y campos de texto.
        resultado = self.controller.buscar(texto)
        registros = self.procesar_resultado(resultado)

        if registros is None:
            return

        # Si es numérico, intentar también la búsqueda por ID.
        # Si ese ID no existe, conservar los resultados anteriores.
        if texto.isdigit():

            resultado_id = self.controller.obtener(int(texto))

            if resultado_id.get("exito"):
                registros_id = resultado_id.get("datos", [])

                encontrados = {
                    str(registro["id_escena"]): registro
                    for registro in registros
                }

                for registro in registros_id:
                    encontrados[str(registro["id_escena"])] = registro

                registros = list(encontrados.values())

        self.cargar_tabla(registros)

        if not registros:
            self.mostrar_mensaje(
                "Búsqueda",
                "No se encontraron escenas con ese criterio."
            )

    def obtener_datos_formulario(self):

        datos = {
            campo: self.variables[etiqueta].get().strip()
            for etiqueta, campo in self.campos.items()
        }

        if not datos["num_escena"]:
            self.mostrar_advertencia(
                "Validación",
                "El número de escena es obligatorio."
            )
            return None

        try:
            datos["num_escena"] = int(datos["num_escena"])

            if datos["num_escena"] <= 0:
                raise ValueError

        except ValueError:
            self.mostrar_advertencia(
                "Validación",
                "El número de escena debe ser un entero positivo."
            )
            return None

        cod_produccion = self.obtener_codigo_combo(
            self.produccion_var,
            self.producciones
        )

        if cod_produccion is None:
            self.mostrar_advertencia(
                "Validación",
                "Debes seleccionar una producción válida."
            )
            return None

        cod_localizacion = self.obtener_codigo_combo(
            self.localizacion_var,
            self.localizaciones
        )

        datos["cod_produccion"] = cod_produccion
        datos["cod_localizacion"] = cod_localizacion

        tiempo = datos["tiempo_estimado"]

        if tiempo:
            try:
                if len(tiempo) == 5:
                    tiempo = tiempo + ":00"

                datetime.strptime(tiempo, "%H:%M:%S")
                datos["tiempo_estimado"] = tiempo

            except ValueError:
                self.mostrar_advertencia(
                    "Validación",
                    "El tiempo debe tener formato HH:MM o HH:MM:SS."
                )
                return None
        else:
            datos["tiempo_estimado"] = None

        for campo in datos:
            if datos[campo] == "":
                datos[campo] = None

        if not datos["estado"]:
            datos["estado"] = "pendiente"

        return datos

    def crear(self):

        datos = self.obtener_datos_formulario()

        if datos is None:
            return

        resultado = self.controller.insertar(
            datos["num_escena"],
            datos["cod_produccion"],
            datos["cod_localizacion"],
            datos["guion_asociado"],
            datos["descripcion"],
            datos["personajes_involucrados"],
            datos["tiempo_estimado"],
            datos["complejidad_tecnica"],
            datos["necesidades_especiales"],
            datos["estado"]
        )

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "La escena fue creada correctamente."
            )

            self.limpiar_formulario()
            self.listar()

        else:
            self.mostrar_error(
                "Error al crear",
                resultado.get(
                    "mensaje",
                    "No fue posible crear la escena."
                )
            )

    def actualizar(self):

        seleccion = self.tabla.selection()

        if not seleccion:
            self.mostrar_advertencia(
                "Actualizar",
                "Selecciona una escena de la tabla."
            )
            return

        datos = self.obtener_datos_formulario()

        if datos is None:
            return

        valores = self.tabla.item(seleccion[0], "values")
        id_escena = int(valores[0])

        resultado = self.controller.actualizar(
            id_escena,
            datos["num_escena"],
            datos["cod_produccion"],
            datos["cod_localizacion"],
            datos["guion_asociado"],
            datos["descripcion"],
            datos["personajes_involucrados"],
            datos["tiempo_estimado"],
            datos["complejidad_tecnica"],
            datos["necesidades_especiales"],
            datos["estado"]
        )

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "La escena fue actualizada correctamente."
            )

            self.limpiar_formulario()
            self.listar()

        else:
            self.mostrar_error(
                "Error al actualizar",
                resultado.get(
                    "mensaje",
                    "No fue posible actualizar la escena."
                )
            )

    def eliminar(self):

        seleccion = self.tabla.selection()

        if not seleccion:
            self.mostrar_advertencia(
                "Eliminar",
                "Selecciona una escena de la tabla."
            )
            return

        valores = self.tabla.item(seleccion[0], "values")
        id_escena = int(valores[0])

        if not self.confirmar(
            "Confirmar eliminación",
            f"¿Deseas eliminar la escena con ID {id_escena}?"
        ):
            return

        resultado = self.controller.eliminar(id_escena)

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "La escena fue eliminada correctamente."
            )

            self.limpiar_formulario()
            self.listar()

        else:
            self.mostrar_error(
                "Error al eliminar",
                resultado.get(
                    "mensaje",
                    "No fue posible eliminar la escena."
                )
            )

    def seleccionar_registro(self, evento=None):

        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")
        columnas = self.tabla["columns"]

        registro = dict(zip(columnas, valores))

        for etiqueta, campo in self.campos.items():
            valor = registro.get(campo, "")

            self.variables[etiqueta].set(
                "" if valor in (None, "None") else str(valor)
            )

        cod_produccion = str(registro.get("cod_produccion", ""))

        self.produccion_var.set(
            self.producciones.get(cod_produccion, "")
        )

        cod_localizacion = registro.get("cod_localizacion")

        if cod_localizacion in (None, "", "None"):
            self.localizacion_var.set("Sin localización")
        else:
            self.localizacion_var.set(
                self.localizaciones.get(str(cod_localizacion), "")
            )

    def limpiar_formulario(self):

        for variable in self.variables.values():
            variable.set("")

        self.produccion_var.set("")
        self.localizacion_var.set("")
        self.buscar_var.set("")

        self.tabla.selection_remove(
            self.tabla.selection()
        )
