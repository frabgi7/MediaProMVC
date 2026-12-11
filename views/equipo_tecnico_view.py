
from datetime import datetime
import tkinter as tk
from tkinter import ttk

from views.base_view import BaseView
from controllers.equipo_tecnico_controller import EquipoTecnicoController


class EquipoTecnicoView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Equipos técnicos")

        self.controller = EquipoTecnicoController()
        self.variables = {}
        self.codigo_seleccionado = None

        self.campos = [
            ("Número de inventario", "num_inventario"),
            ("Categoría", "categoria"),
            ("Marca", "marca"),
            ("Modelo", "modelo"),
            ("Características técnicas", "caracteristicas_tecnicas"),
            ("Fecha de adquisición (AAAA-MM-DD)", "fecha_adquisicion"),
            ("Valor", "valor"),
            ("Estado", "estado"),
            ("Disponibilidad", "disponibilidad"),
            ("Seguro", "seguro"),
            ("Mantenimientos programados (AAAA-MM-DD)",
             "mantenimientos_programados")
        ]

        self.crear_interfaz()
        self.listar()

    def crear_interfaz(self):
        contenedor = ttk.Frame(self.frame)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="GESTIÓN DE EQUIPOS TÉCNICOS",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))

        formulario = ttk.LabelFrame(
            contenedor,
            text="Información del equipo",
            padding=12
        )
        formulario.pack(fill="x", pady=5)

        for indice, (etiqueta, campo) in enumerate(self.campos):
            fila = indice // 2
            columna = (indice % 2) * 2

            ttk.Label(
                formulario,
                text=etiqueta
            ).grid(
                row=fila,
                column=columna,
                sticky="w",
                padx=5,
                pady=6
            )

            variable = tk.StringVar()
            self.variables[campo] = variable

            entrada = ttk.Entry(
                formulario,
                textvariable=variable,
                width=35
            )
            entrada.grid(
                row=fila,
                column=columna + 1,
                sticky="ew",
                padx=5,
                pady=6
            )

            if campo == "num_inventario":
                self.entrada_inventario = entrada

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

        busqueda = ttk.LabelFrame(
            contenedor,
            text="Buscar equipos",
            padding=10
        )
        busqueda.pack(fill="x", pady=5)

        self.texto_busqueda = tk.StringVar()

        ttk.Entry(
            busqueda,
            textvariable=self.texto_busqueda,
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

        tabla_frame = ttk.LabelFrame(
            contenedor,
            text="Equipos registrados",
            padding=8
        )
        tabla_frame.pack(fill="both", expand=True, pady=8)

        columnas = [campo for _, campo in self.campos]

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            height=10
        )

        for etiqueta, campo in self.campos:
            self.tabla.heading(campo, text=etiqueta)
            self.tabla.column(
                campo,
                width=145,
                minwidth=100,
                anchor="center"
            )

        scroll_vertical = ttk.Scrollbar(
            tabla_frame,
            orient="vertical",
            command=self.tabla.yview
        )

        scroll_horizontal = ttk.Scrollbar(
            tabla_frame,
            orient="horizontal",
            command=self.tabla.xview
        )

        self.tabla.configure(
            yscrollcommand=scroll_vertical.set,
            xscrollcommand=scroll_horizontal.set
        )

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_vertical.grid(row=0, column=1, sticky="ns")
        scroll_horizontal.grid(row=1, column=0, sticky="ew")

        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_registro
        )

    def obtener_valores(self):
        valores = {}

        for _, campo in self.campos:
            valor = self.variables[campo].get().strip()
            valores[campo] = valor if valor else None

        if not valores["num_inventario"]:
            raise ValueError(
                "El número de inventario es obligatorio."
            )

        if not valores["categoria"]:
            raise ValueError(
                "La categoría es obligatoria."
            )

        if valores["valor"] is not None:
            try:
                valores["valor"] = float(valores["valor"])
            except ValueError:
                raise ValueError(
                    "El valor debe ser un número válido."
                )

            if valores["valor"] < 0:
                raise ValueError(
                    "El valor no puede ser negativo."
                )

        for campo in [
            "fecha_adquisicion",
            "mantenimientos_programados"
        ]:
            if valores[campo] is not None:
                try:
                    datetime.strptime(
                        valores[campo],
                        "%Y-%m-%d"
                    )
                except ValueError:
                    raise ValueError(
                        f"El campo {campo} debe tener el formato "
                        "AAAA-MM-DD."
                    )

        return valores

    @staticmethod
    def mostrar_resultado(resultado):
        if not isinstance(resultado, dict):
            return False, "El controlador devolvió una respuesta inesperada."

        if resultado.get("exito"):
            return True, resultado.get(
                "mensaje",
                "Operación realizada correctamente."
            )

        return False, resultado.get(
            "mensaje",
            "No fue posible completar la operación."
        )

    def crear(self):
        try:
            valores = self.obtener_valores()

            if self.codigo_seleccionado is not None:
                self.mostrar_advertencia(
                    "Registro seleccionado",
                    "Pulsa Limpiar antes de crear un equipo nuevo."
                )
                return

            resultado = self.controller.insertar(
                valores["num_inventario"],
                valores["categoria"],
                valores["marca"],
                valores["modelo"],
                valores["caracteristicas_tecnicas"],
                valores["fecha_adquisicion"],
                valores["valor"],
                valores["estado"],
                valores["disponibilidad"],
                valores["seguro"],
                valores["mantenimientos_programados"]
            )

            exito, mensaje = self.mostrar_resultado(resultado)

            if exito:
                self.mostrar_mensaje("Éxito", mensaje)
                self.limpiar_formulario()
                self.listar()
            else:
                self.mostrar_error("Error al crear", mensaje)

        except ValueError as error:
            self.mostrar_advertencia("Validación", str(error))
        except Exception as error:
            self.mostrar_error("Error", str(error))

    def actualizar(self):
        try:
            if self.codigo_seleccionado is None:
                self.mostrar_advertencia(
                    "Seleccionar equipo",
                    "Selecciona primero un equipo de la tabla."
                )
                return

            valores = self.obtener_valores()

            if valores["num_inventario"] != self.codigo_seleccionado:
                self.mostrar_advertencia(
                    "Número de inventario",
                    "No puedes cambiar la clave primaria del equipo."
                )
                return

            resultado = self.controller.actualizar(
                self.codigo_seleccionado,
                valores["categoria"],
                valores["marca"],
                valores["modelo"],
                valores["caracteristicas_tecnicas"],
                valores["fecha_adquisicion"],
                valores["valor"],
                valores["estado"],
                valores["disponibilidad"],
                valores["seguro"],
                valores["mantenimientos_programados"]
            )

            exito, mensaje = self.mostrar_resultado(resultado)

            if exito:
                self.mostrar_mensaje("Éxito", mensaje)
                self.limpiar_formulario()
                self.listar()
            else:
                self.mostrar_error("Error al actualizar", mensaje)

        except ValueError as error:
            self.mostrar_advertencia("Validación", str(error))
        except Exception as error:
            self.mostrar_error("Error", str(error))

    def eliminar(self):
        if self.codigo_seleccionado is None:
            self.mostrar_advertencia(
                "Seleccionar equipo",
                "Selecciona primero un equipo de la tabla."
            )
            return

        confirmar = self.confirmar(
            "Confirmar eliminación",
            f"¿Deseas eliminar el equipo "
            f"{self.codigo_seleccionado}?"
        )

        if not confirmar:
            return

        try:
            resultado = self.controller.eliminar(
                self.codigo_seleccionado
            )

            exito, mensaje = self.mostrar_resultado(resultado)

            if exito:
                self.mostrar_mensaje("Éxito", mensaje)
                self.limpiar_formulario()
                self.listar()
            else:
                self.mostrar_error("Error al eliminar", mensaje)

        except Exception as error:
            self.mostrar_error("Error", str(error))

    def listar(self):
        try:
            resultado = self.controller.listar()
            exito, mensaje = self.mostrar_resultado(resultado)

            if not exito:
                self.mostrar_error("Error al listar", mensaje)
                return

            self.cargar_tabla(resultado.get("datos", []))

        except Exception as error:
            self.mostrar_error("Error", str(error))

    def buscar(self):
        texto = self.texto_busqueda.get().strip()

        if not texto:
            self.mostrar_advertencia(
                "Búsqueda",
                "Escribe un número de inventario, categoría, marca, "
                "modelo, estado o disponibilidad."
            )
            return

        try:
            resultado = self.controller.buscar(texto)
            exito, mensaje = self.mostrar_resultado(resultado)

            if not exito:
                self.mostrar_error("Error al buscar", mensaje)
                return

            datos = resultado.get("datos", [])
            self.cargar_tabla(datos)

            if not datos:
                self.mostrar_mensaje(
                    "Búsqueda",
                    "No se encontraron equipos con ese criterio."
                )

        except Exception as error:
            self.mostrar_error("Error", str(error))

    def cargar_tabla(self, registros):
        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        for registro in registros:
            valores = [
                registro.get(campo)
                for _, campo in self.campos
            ]

            valores = [
                "" if valor is None else valor
                for valor in valores
            ]

            self.tabla.insert("", "end", values=valores)

    def seleccionar_registro(self, evento=None):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(
            seleccion[0],
            "values"
        )

        for indice, (_, campo) in enumerate(self.campos):
            self.variables[campo].set(valores[indice])

        self.codigo_seleccionado = valores[0]

    def limpiar_formulario(self):
        for variable in self.variables.values():
            variable.set("")

        self.codigo_seleccionado = None
        self.tabla.selection_remove(
            self.tabla.selection()
        )
        self.texto_busqueda.set("")
