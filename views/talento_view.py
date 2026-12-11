
import os
import shutil
import uuid
from datetime import datetime
import tkinter as tk
from tkinter import ttk, filedialog

from PIL import Image, ImageTk

from views.base_view import BaseView
from controllers.talento_controller import TalentoController


class TalentoView(BaseView):

    def __init__(self, parent):
        super().__init__(parent, "Talentos")

        self.controller = TalentoController()

        self.variables = {}

        # Variable interna para almacenar la ruta de la fotografía.
        # No necesita aparecer como campo de texto en el formulario.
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

    def crear_interfaz(self):

        contenedor = ttk.Frame(self.frame)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="GESTIÓN DE TALENTOS",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 10))

        zona_principal = ttk.Frame(contenedor)
        zona_principal.pack(fill="both", expand=True)

        formulario = ttk.LabelFrame(
            zona_principal,
            text="Información del talento",
            padding=10
        )

        formulario.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        for indice, (etiqueta, campo) in enumerate(self.campos):

            ttk.Label(
                formulario,
                text=etiqueta
            ).grid(
                row=indice,
                column=0,
                sticky="w",
                padx=5,
                pady=5
            )

            variable = tk.StringVar()
            self.variables[campo] = variable

            ttk.Entry(
                formulario,
                textvariable=variable,
                width=38
            ).grid(
                row=indice,
                column=1,
                sticky="ew",
                padx=5,
                pady=5
            )

        formulario.columnconfigure(1, weight=1)

        zona_fotografia = ttk.LabelFrame(
            zona_principal,
            text="Fotografía del talento",
            padding=10
        )

        zona_fotografia.pack(
            side="right",
            fill="y",
            padx=5
        )

        self.etiqueta_imagen = ttk.Label(
            zona_fotografia,
            text="Sin fotografía",
            anchor="center",
            width=25
        )

        self.etiqueta_imagen.pack(
            padx=5,
            pady=10
        )

        ttk.Button(
            zona_fotografia,
            text="Seleccionar fotografía",
            command=self.seleccionar_fotografia
        ).pack(fill="x", pady=5)

        ttk.Button(
            zona_fotografia,
            text="Quitar fotografía",
            command=self.quitar_fotografia
        ).pack(fill="x", pady=5)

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
            text="Buscar talentos",
            padding=8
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
            text="Talentos registrados",
            padding=8
        )

        tabla_frame.pack(
            fill="both",
            expand=True,
            pady=5
        )

        columnas = [
            "cod_talento",
            "nombres",
            "apellidos",
            "doc_identidad",
            "fecha_nacimiento",
            "representante",
            "disponibilidad",
            "categoria_sindical",
            "cache",
            "ruta_fotografia"
        ]

        self.columnas = columnas

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            height=8
        )

        encabezados = {
            "cod_talento": "ID",
            "nombres": "Nombres",
            "apellidos": "Apellidos",
            "doc_identidad": "Documento",
            "fecha_nacimiento": "Nacimiento",
            "representante": "Representante",
            "disponibilidad": "Disponibilidad",
            "categoria_sindical": "Categoría sindical",
            "cache": "Caché",
            "ruta_fotografia": "Ruta fotografía"
        }

        for campo in columnas:

            self.tabla.heading(
                campo,
                text=encabezados[campo]
            )

            self.tabla.column(
                campo,
                width=125,
                minwidth=90,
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

        self.tabla.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scroll_vertical.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        scroll_horizontal.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_registro
        )

    def seleccionar_fotografia(self):

        ruta = filedialog.askopenfilename(
            title="Seleccionar fotografía del talento",
            filetypes=[
                ("Imágenes", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not ruta:
            return

        try:

            extension = os.path.splitext(ruta)[1].lower()

            if extension not in [
                ".png",
                ".jpg",
                ".jpeg",
                ".bmp",
                ".gif"
            ]:

                self.mostrar_advertencia(
                    "Formato no válido",
                    "Selecciona una imagen PNG, JPG, JPEG, BMP o GIF."
                )
                return

            with Image.open(ruta) as imagen:
                imagen.verify()

            nombre_archivo = (
                f"talento_{uuid.uuid4().hex}{extension}"
            )

            destino = os.path.join(
                self.directorio_imagenes,
                nombre_archivo
            )

            shutil.copy2(ruta, destino)

            self.ruta_imagen_seleccionada = os.path.join(
                "imagenes",
                nombre_archivo
            ).replace("\\", "/")

            self.variables["ruta_fotografia"].set(
                self.ruta_imagen_seleccionada
            )

            self.mostrar_previsualizacion(destino)

        except Exception as error:

            self.mostrar_error(
                "Error de fotografía",
                f"No fue posible cargar la imagen: {error}"
            )

    def mostrar_previsualizacion(self, ruta):

        try:

            imagen = Image.open(ruta).convert("RGB")
            imagen.thumbnail((180, 180))

            self.imagen_preview = ImageTk.PhotoImage(imagen)

            self.etiqueta_imagen.configure(
                image=self.imagen_preview,
                text=""
            )

        except Exception as error:

            self.mostrar_error(
                "Error",
                f"No fue posible mostrar la fotografía: {error}"
            )

    def cargar_fotografia_guardada(self, ruta_relativa):

        if not ruta_relativa:
            self.quitar_previsualizacion()
            return

        ruta_absoluta = os.path.join(
            self.directorio_proyecto,
            ruta_relativa.replace("/", os.sep)
        )

        if os.path.isfile(ruta_absoluta):

            self.ruta_imagen_seleccionada = ruta_relativa

            self.mostrar_previsualizacion(
                ruta_absoluta
            )

        else:
            self.quitar_previsualizacion()

    def quitar_previsualizacion(self):

        self.imagen_preview = None

        self.etiqueta_imagen.configure(
            image="",
            text="Sin fotografía"
        )

    def quitar_fotografia(self):

        self.ruta_imagen_seleccionada = None

        self.variables["ruta_fotografia"].set("")

        self.quitar_previsualizacion()

    def obtener_valores(self):

        valores = {
            campo: variable.get().strip() or None
            for campo, variable in self.variables.items()
        }

        if not valores["nombres"]:
            raise ValueError("Los nombres son obligatorios.")

        if not valores["apellidos"]:
            raise ValueError("Los apellidos son obligatorios.")

        if not valores["doc_identidad"]:
            raise ValueError(
                "El documento de identidad es obligatorio."
            )

        if len(valores["doc_identidad"]) > 20:
            raise ValueError(
                "El documento no puede superar 20 caracteres."
            )

        if valores["fecha_nacimiento"]:

            try:

                datetime.strptime(
                    valores["fecha_nacimiento"],
                    "%Y-%m-%d"
                )

            except ValueError:

                raise ValueError(
                    "La fecha de nacimiento debe tener formato AAAA-MM-DD."
                )

        if valores["cache"] is not None:

            try:

                valores["cache"] = float(
                    valores["cache"]
                )

            except ValueError:

                raise ValueError(
                    "El caché debe ser un número válido."
                )

            if valores["cache"] < 0:

                raise ValueError(
                    "El caché no puede ser negativo."
                )

        ruta = valores["ruta_fotografia"]

        if ruta and len(ruta) > 255:

            raise ValueError(
                "La ruta de fotografía no puede superar 255 caracteres."
            )

        return valores

    @staticmethod
    def mostrar_resultado(resultado):

        if not isinstance(resultado, dict):
            return False, "Respuesta inesperada del controlador."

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
                    "Pulsa Limpiar antes de crear un talento nuevo."
                )
                return

            resultado = self.controller.insertar(
                valores["nombres"],
                valores["apellidos"],
                valores["doc_identidad"],
                valores["fecha_nacimiento"],
                valores["representante"],
                valores["caracteristicas_fisicas"],
                valores["habilidades_especiales"],
                valores["trabajos_previos"],
                valores["disponibilidad"],
                valores["categoria_sindical"],
                valores["cache"],
                valores["ruta_fotografia"]
            )

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if exito:

                self.mostrar_mensaje(
                    "Éxito",
                    mensaje
                )

                self.limpiar_formulario()
                self.listar()

            else:

                self.mostrar_error(
                    "Error al crear",
                    mensaje
                )

        except ValueError as error:

            self.mostrar_advertencia(
                "Validación",
                str(error)
            )

        except Exception as error:

            self.mostrar_error(
                "Error",
                str(error)
            )

    def actualizar(self):

        try:

            if self.codigo_seleccionado is None:

                self.mostrar_advertencia(
                    "Seleccionar talento",
                    "Selecciona un talento de la tabla."
                )
                return

            valores = self.obtener_valores()

            resultado = self.controller.actualizar(
                self.codigo_seleccionado,
                valores["nombres"],
                valores["apellidos"],
                valores["doc_identidad"],
                valores["fecha_nacimiento"],
                valores["representante"],
                valores["caracteristicas_fisicas"],
                valores["habilidades_especiales"],
                valores["trabajos_previos"],
                valores["disponibilidad"],
                valores["categoria_sindical"],
                valores["cache"],
                valores["ruta_fotografia"]
            )

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if exito:

                self.mostrar_mensaje(
                    "Éxito",
                    mensaje
                )

                self.limpiar_formulario()
                self.listar()

            else:

                self.mostrar_error(
                    "Error al actualizar",
                    mensaje
                )

        except ValueError as error:

            self.mostrar_advertencia(
                "Validación",
                str(error)
            )

        except Exception as error:

            self.mostrar_error(
                "Error",
                str(error)
            )

    def eliminar(self):

        if self.codigo_seleccionado is None:

            self.mostrar_advertencia(
                "Seleccionar talento",
                "Selecciona primero un talento de la tabla."
            )
            return

        confirmar = self.confirmar(
            "Confirmar eliminación",
            f"¿Deseas eliminar el talento con ID "
            f"{self.codigo_seleccionado}?"
        )

        if not confirmar:
            return

        try:

            resultado = self.controller.eliminar(
                self.codigo_seleccionado
            )

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if exito:

                self.mostrar_mensaje(
                    "Éxito",
                    mensaje
                )

                self.limpiar_formulario()
                self.listar()

            else:

                self.mostrar_error(
                    "Error al eliminar",
                    mensaje
                )

        except Exception as error:

            self.mostrar_error(
                "Error",
                str(error)
            )

    def listar(self):

        try:

            resultado = self.controller.listar()

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if not exito:

                self.mostrar_error(
                    "Error al listar",
                    mensaje
                )
                return

            self.cargar_tabla(
                resultado.get("datos", [])
            )

        except Exception as error:

            self.mostrar_error(
                "Error",
                str(error)
            )

    def buscar(self):

        texto = self.texto_busqueda.get().strip()

        if not texto:

            self.mostrar_advertencia(
                "Búsqueda",
                "Escribe un nombre, apellido, documento o representante."
            )
            return

        try:

            resultado = self.controller.buscar(texto)

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if not exito:

                self.mostrar_error(
                    "Error al buscar",
                    mensaje
                )
                return

            datos = resultado.get("datos", [])

            self.cargar_tabla(datos)

            if not datos:

                self.mostrar_mensaje(
                    "Búsqueda",
                    "No se encontraron talentos."
                )

        except Exception as error:

            self.mostrar_error(
                "Error",
                str(error)
            )

    def cargar_tabla(self, registros):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        for registro in registros:

            valores = [
                registro.get(campo)
                for campo in self.columnas
            ]

            valores = [
                "" if valor is None else valor
                for valor in valores
            ]

            self.tabla.insert(
                "",
                "end",
                values=valores
            )

    def seleccionar_registro(self, evento=None):

        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores_tabla = self.tabla.item(
            seleccion[0],
            "values"
        )

        self.codigo_seleccionado = int(
            valores_tabla[0]
        )

        try:

            resultado = self.controller.obtener(
                self.codigo_seleccionado
            )

            exito, mensaje = self.mostrar_resultado(
                resultado
            )

            if not exito:

                self.mostrar_error(
                    "Error",
                    mensaje
                )
                return

            registros = resultado.get("datos", [])

            if not registros:
                return

            registro = registros[0]

            for campo, variable in self.variables.items():

                valor = registro.get(campo)

                variable.set(
                    "" if valor is None else str(valor)
                )

            self.cargar_fotografia_guardada(
                registro.get("ruta_fotografia")
            )

        except Exception as error:

            self.mostrar_error(
                "Error al seleccionar",
                str(error)
            )

    def limpiar_formulario(self):

        for variable in self.variables.values():
            variable.set("")

        self.codigo_seleccionado = None
        self.ruta_imagen_seleccionada = None

        self.quitar_previsualizacion()

        self.texto_busqueda.set("")

        self.tabla.selection_remove(
            self.tabla.selection()
        )
