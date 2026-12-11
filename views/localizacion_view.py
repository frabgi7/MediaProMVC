
import tkinter as tk
from tkinter import ttk, messagebox

from views.base_view import BaseView
from controllers.localizacion_controller import LocalizacionController


class LocalizacionView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Localizaciones")

        self.controller = LocalizacionController()

        self.campos = [
            "nombre",
            "direccion",
            "coordenadas",
            "tipo",
            "propietario",
            "caracteristicas",
            "permisos",
            "costo",
            "limitaciones",
            "facilidades",
            "accesibilidad"
        ]

        self.variables = {
            campo: tk.StringVar()
            for campo in self.campos
        }

        self.id_seleccionado = None

        self.crear_interfaz()
        self.listar()

    def crear_interfaz(self):
        ttk.Label(
            self.frame,
            text="GESTIÓN DE LOCALIZACIONES",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=(0, 12))

        formulario = ttk.LabelFrame(
            self.frame,
            text="Información de la localización",
            padding=12
        )
        formulario.pack(fill="x", pady=5)

        for indice, campo in enumerate(self.campos):
            fila = indice // 3
            columna = (indice % 3) * 2

            ttk.Label(
                formulario,
                text=campo.replace("_", " ").capitalize()
            ).grid(
                row=fila,
                column=columna,
                sticky="w",
                padx=5,
                pady=6
            )

            ttk.Entry(
                formulario,
                textvariable=self.variables[campo],
                width=25
            ).grid(
                row=fila,
                column=columna + 1,
                sticky="ew",
                padx=5,
                pady=6
            )

        for columna in range(6):
            formulario.columnconfigure(columna, weight=1)

        botones = ttk.Frame(self.frame)
        botones.pack(fill="x", pady=10)

        ttk.Button(
            botones,
            text="Crear",
            command=self.insertar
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

        busqueda = ttk.Frame(self.frame)
        busqueda.pack(fill="x", pady=8)

        ttk.Label(
            busqueda,
            text="Buscar localización:"
        ).pack(side="left", padx=5)

        self.busqueda_var = tk.StringVar()

        ttk.Entry(
            busqueda,
            textvariable=self.busqueda_var,
            width=35
        ).pack(side="left", padx=5)

        ttk.Button(
            busqueda,
            text="Buscar",
            command=self.buscar
        ).pack(side="left", padx=5)

        ttk.Button(
            busqueda,
            text="Mostrar todas",
            command=self.listar
        ).pack(side="left", padx=5)

        tabla_frame = ttk.Frame(self.frame)
        tabla_frame.pack(fill="both", expand=True, pady=8)

        columnas = (
            "cod_localizacion",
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
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings"
        )

        encabezados = {
            "cod_localizacion": "ID",
            "nombre": "Nombre",
            "direccion": "Dirección",
            "coordenadas": "Coordenadas",
            "tipo": "Tipo",
            "propietario": "Propietario",
            "caracteristicas": "Características",
            "permisos_necesarios": "Permisos",
            "costo": "Costo",
            "limitaciones_uso": "Limitaciones",
            "facilidades": "Facilidades",
            "accesibilidad": "Accesibilidad"
        }

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=encabezados[columna]
            )

            self.tabla.column(
                columna,
                width=130,
                minwidth=90,
                anchor="center"
            )

        self.tabla.column(
            "cod_localizacion",
            width=55,
            minwidth=55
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

    def obtener_parametros(self):
        datos = []

        for campo in self.campos:
            valor = self.variables[campo].get().strip()

            if campo == "nombre" and not valor:
                raise ValueError("El nombre es obligatorio.")

            if campo == "costo":
                if valor:
                    try:
                        valor = float(valor.replace(",", "."))
                    except ValueError:
                        raise ValueError(
                            "El costo debe ser un valor numérico."
                        )

                    if valor < 0:
                        raise ValueError(
                            "El costo no puede ser negativo."
                        )
                else:
                    valor = None
            else:
                valor = valor if valor else None

            datos.append(valor)

        return datos

    def mostrar_resultado(self, resultado):
        if not resultado.get("exito"):
            messagebox.showerror(
                "Error",
                resultado.get(
                    "mensaje",
                    "No fue posible completar la operación."
                )
            )
            return False

        return True

    def insertar(self):
        try:
            parametros = self.obtener_parametros()

            resultado = self.controller.insertar(*parametros)

            if self.mostrar_resultado(resultado):
                messagebox.showinfo(
                    "Localizaciones",
                    "Localización creada correctamente."
                )

                self.limpiar_formulario()
                self.listar()

        except ValueError as error:
            messagebox.showwarning("Validación", str(error))

    def actualizar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning(
                "Localizaciones",
                "Seleccione una localización de la tabla."
            )
            return

        try:
            parametros = self.obtener_parametros()

            resultado = self.controller.actualizar(
                self.id_seleccionado,
                *parametros
            )

            if self.mostrar_resultado(resultado):
                messagebox.showinfo(
                    "Localizaciones",
                    "Localización actualizada correctamente."
                )

                self.limpiar_formulario()
                self.listar()

        except ValueError as error:
            messagebox.showwarning("Validación", str(error))

    def eliminar(self):
        if self.id_seleccionado is None:
            messagebox.showwarning(
                "Localizaciones",
                "Seleccione una localización de la tabla."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Desea eliminar la localización con ID "
            f"{self.id_seleccionado}?"
        )

        if not confirmar:
            return

        resultado = self.controller.eliminar(self.id_seleccionado)

        if self.mostrar_resultado(resultado):
            messagebox.showinfo(
                "Localizaciones",
                "Localización eliminada correctamente."
            )

            self.limpiar_formulario()
            self.listar()

    def listar(self):
        resultado = self.controller.listar()

        if not self.mostrar_resultado(resultado):
            return

        self.cargar_tabla(resultado.get("datos", []))

    def buscar(self):
        texto = self.busqueda_var.get().strip()

        if not texto:
            messagebox.showwarning(
                "Búsqueda",
                "Escriba un nombre o un ID para buscar."
            )
            return

        if texto.isdigit():
            resultado = self.controller.obtener(int(texto))
        else:
            resultado = self.controller.buscar(texto)

        if self.mostrar_resultado(resultado):
            self.cargar_tabla(resultado.get("datos", []))

    def cargar_tabla(self, registros):
        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        for registro in registros:
            valores = (
                registro.get("cod_localizacion"),
                registro.get("nombre"),
                registro.get("direccion"),
                registro.get("coordenadas"),
                registro.get("tipo"),
                registro.get("propietario"),
                registro.get("caracteristicas"),
                registro.get("permisos_necesarios"),
                registro.get("costo"),
                registro.get("limitaciones_uso"),
                registro.get("facilidades"),
                registro.get("accesibilidad")
            )

            self.tabla.insert("", "end", values=valores)

    def seleccionar_registro(self, evento=None):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_seleccionado = int(valores[0])

        posiciones = {
            "nombre": 1,
            "direccion": 2,
            "coordenadas": 3,
            "tipo": 4,
            "propietario": 5,
            "caracteristicas": 6,
            "permisos": 7,
            "costo": 8,
            "limitaciones": 9,
            "facilidades": 10,
            "accesibilidad": 11
        }

        for campo, posicion in posiciones.items():
            valor = valores[posicion]

            self.variables[campo].set(
                "" if valor is None or str(valor) == "None"
                else str(valor)
            )

    def limpiar_formulario(self):
        self.id_seleccionado = None

        for variable in self.variables.values():
            variable.set("")

        for seleccion in self.tabla.selection():
            self.tabla.selection_remove(seleccion)
