
import tkinter as tk
from tkinter import ttk

from views.base_view import BaseView
from controllers.personal_controller import PersonalController


class PersonalView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Gestión de personal")

        self.controller = PersonalController()

        self.campos = {
            "Nombres": "nombres",
            "Apellidos": "apellidos",
            "Especialidad": "especialidad",
            "Experiencia previa": "experiencia_previa",
            "Portafolio": "portfolio",
            "Disponibilidad": "disponibilidad",
            "Tarifa diaria": "tarifa_diaria",
            "Contacto": "contacto"
        }

        self.variables = {
            campo: tk.StringVar()
            for campo in self.campos
        }

        self.crear_interfaz()
        self.listar()

    def crear_interfaz(self):
        contenedor = ttk.Frame(self.frame)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="GESTIÓN DE PERSONAL",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))

        formulario = ttk.LabelFrame(
            contenedor,
            text="Información del personal",
            padding=10
        )
        formulario.pack(fill="x", pady=5)

        for indice, (etiqueta, campo) in enumerate(self.campos.items()):
            fila = indice // 2
            columna = (indice % 2) * 2

            ttk.Label(
                formulario,
                text=etiqueta + ":"
            ).grid(row=fila, column=columna, sticky="w", padx=5, pady=6)

            ttk.Entry(
                formulario,
                textvariable=self.variables[etiqueta],
                width=35
            ).grid(row=fila, column=columna + 1, sticky="ew", padx=5, pady=6)

        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        botones = ttk.Frame(contenedor)
        botones.pack(fill="x", pady=10)

        ttk.Button(
            botones, text="Crear",
            command=self.crear
        ).pack(side="left", padx=4)

        ttk.Button(
            botones, text="Actualizar",
            command=self.actualizar
        ).pack(side="left", padx=4)

        ttk.Button(
            botones, text="Eliminar",
            command=self.eliminar
        ).pack(side="left", padx=4)

        ttk.Button(
            botones, text="Limpiar",
            command=self.limpiar_formulario
        ).pack(side="left", padx=4)

        ttk.Button(
            botones, text="Listar",
            command=self.listar
        ).pack(side="left", padx=4)

        busqueda = ttk.LabelFrame(
            contenedor,
            text="Buscar personal por ID, nombres o apellidos",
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
            "cod_personal",
            "nombres",
            "apellidos",
            "especialidad",
            "experiencia_previa",
            "portfolio",
            "disponibilidad",
            "tarifa_diaria",
            "contacto"
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings"
        )

        encabezados = {
            "cod_personal": "ID",
            "nombres": "Nombres",
            "apellidos": "Apellidos",
            "especialidad": "Especialidad",
            "experiencia_previa": "Experiencia",
            "portfolio": "Portafolio",
            "disponibilidad": "Disponibilidad",
            "tarifa_diaria": "Tarifa diaria",
            "contacto": "Contacto"
        }

        anchos = {
            "cod_personal": 50,
            "nombres": 110,
            "apellidos": 110,
            "especialidad": 110,
            "experiencia_previa": 120,
            "portfolio": 150,
            "disponibilidad": 110,
            "tarifa_diaria": 100,
            "contacto": 130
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
            resultado.get("mensaje", "No fue posible completar la operación.")
        )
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
                "Escribe un ID, nombre o apellido para buscar."
            )
            return

        if texto.isdigit():
            resultado = self.controller.obtener(int(texto))
        else:
            resultado = self.controller.buscar(texto)

        registros = self.procesar_resultado(resultado)

        if registros is not None:
            self.cargar_tabla(registros)

    def obtener_datos_formulario(self):
        datos = {
            campo: self.variables[etiqueta].get().strip()
            for etiqueta, campo in self.campos.items()
        }

        if not datos["nombres"] or not datos["apellidos"]:
            self.mostrar_advertencia(
                "Validación",
                "Los nombres y apellidos son obligatorios."
            )
            return None

        tarifa = datos["tarifa_diaria"]

        if tarifa:
            try:
                tarifa = float(tarifa)

                if tarifa < 0:
                    raise ValueError

                datos["tarifa_diaria"] = tarifa

            except ValueError:
                self.mostrar_advertencia(
                    "Validación",
                    "La tarifa diaria debe ser un número válido y no negativo."
                )
                return None
        else:
            datos["tarifa_diaria"] = None

        for campo in datos:
            if datos[campo] == "":
                datos[campo] = None

        return datos

    def crear(self):
        datos = self.obtener_datos_formulario()

        if datos is None:
            return

        resultado = self.controller.insertar(
            datos["nombres"],
            datos["apellidos"],
            datos["especialidad"],
            datos["experiencia_previa"],
            datos["portfolio"],
            datos["disponibilidad"],
            datos["tarifa_diaria"],
            datos["contacto"]
        )

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "El registro de personal fue creado correctamente."
            )
            self.limpiar_formulario()
            self.listar()
        else:
            self.mostrar_error(
                "Error al crear",
                resultado.get("mensaje", "No fue posible crear el registro.")
            )

    def actualizar(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            self.mostrar_advertencia(
                "Actualizar",
                "Selecciona un registro de la tabla."
            )
            return

        datos = self.obtener_datos_formulario()

        if datos is None:
            return

        valores = self.tabla.item(seleccion[0], "values")
        cod_personal = int(valores[0])

        resultado = self.controller.actualizar(
            cod_personal,
            datos["nombres"],
            datos["apellidos"],
            datos["especialidad"],
            datos["experiencia_previa"],
            datos["portfolio"],
            datos["disponibilidad"],
            datos["tarifa_diaria"],
            datos["contacto"]
        )

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "El registro de personal fue actualizado correctamente."
            )
            self.limpiar_formulario()
            self.listar()
        else:
            self.mostrar_error(
                "Error al actualizar",
                resultado.get("mensaje", "No fue posible actualizar el registro.")
            )

    def eliminar(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            self.mostrar_advertencia(
                "Eliminar",
                "Selecciona un registro de la tabla."
            )
            return

        valores = self.tabla.item(seleccion[0], "values")
        cod_personal = int(valores[0])

        if not self.confirmar(
            "Confirmar eliminación",
            f"¿Deseas eliminar el registro de personal con ID {cod_personal}?"
        ):
            return

        resultado = self.controller.eliminar(cod_personal)

        if resultado.get("exito"):
            self.mostrar_mensaje(
                "Operación exitosa",
                "El registro fue eliminado correctamente."
            )
            self.limpiar_formulario()
            self.listar()
        else:
            self.mostrar_error(
                "Error al eliminar",
                resultado.get("mensaje", "No fue posible eliminar el registro.")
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

    def limpiar_formulario(self):
        for variable in self.variables.values():
            variable.set("")

        self.buscar_var.set("")
        self.tabla.selection_remove(self.tabla.selection())
