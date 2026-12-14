
import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from models.produccion_model import ProduccionModel


class GraficoView:

    @staticmethod
    def mostrar():
        ventana = None

        try:
            resultado = ProduccionModel.listar()

            if not resultado.get("exito"):
                raise RuntimeError(
                    resultado.get(
                        "mensaje",
                        "No se pudieron consultar las producciones."
                    )
                )

            producciones = resultado.get("datos", [])

            if not producciones:
                messagebox.showinfo(
                    "MediaPro",
                    "No hay producciones para graficar."
                )
                return

            estados = {}

            for produccion in producciones:
                estado = str(
                    produccion.get("estado") or "Sin estado"
                ).strip()

                estados[estado] = estados.get(estado, 0) + 1

            # Crear una única ventana principal de Tkinter
            ventana = tk.Tk()
            ventana.title(
                "MediaPro - Estadísticas de producciones"
            )
            ventana.geometry("850x550")
            ventana.minsize(650, 450)
            ventana.configure(bg="#f4f6f8")

            ventana.protocol(
                "WM_DELETE_WINDOW",
                ventana.destroy
            )

            titulo = ttk.Label(
                ventana,
                text="PRODUCCIONES POR ESTADO",
                font=("Arial", 16, "bold")
            )
            titulo.pack(pady=15)

            figura = Figure(
                figsize=(8, 4.5),
                dpi=100
            )

            eje = figura.add_subplot(111)

            nombres = list(estados.keys())
            cantidades = list(estados.values())

            barras = eje.bar(
                nombres,
                cantidades,
                color="#2878B5",
                width=0.55
            )

            eje.set_title(
                "Distribución de producciones",
                fontsize=13,
                fontweight="bold"
            )

            eje.set_xlabel("Estado")
            eje.set_ylabel("Cantidad de producciones")

            eje.bar_label(
                barras,
                padding=4,
                fontsize=11
            )

            eje.set_ylim(
                0,
                max(cantidades) + 1
            )

            eje.grid(
                axis="y",
                linestyle="--",
                alpha=0.3
            )

            figura.tight_layout()

            lienzo = FigureCanvasTkAgg(
                figura,
                master=ventana
            )

            lienzo.draw()

            lienzo.get_tk_widget().pack(
                fill=tk.BOTH,
                expand=True,
                padx=15,
                pady=10
            )

            total = ttk.Label(
                ventana,
                text=(
                    "Total de producciones registradas: "
                    f"{len(producciones)}"
                ),
                font=("Arial", 11, "bold")
            )

            total.pack(pady=10)

            ventana.mainloop()

        except Exception as error:
            if ventana is not None:
                try:
                    ventana.destroy()
                except tk.TclError:
                    pass

            messagebox.showerror(
                "Error al generar gráfico",
                str(error)
            )
