
import tkinter as tk
from tkinter import ttk, messagebox


class BaseView:

    def __init__(self, parent, titulo=""):
        self.parent = parent
        self.titulo = titulo
        self.frame = ttk.Frame(parent, padding=15)

    def mostrar(self):
        self.frame.pack(fill="both", expand=True)

    def limpiar(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    @staticmethod
    def mostrar_mensaje(titulo, mensaje):
        messagebox.showinfo(titulo, mensaje)

    @staticmethod
    def mostrar_error(titulo, mensaje):
        messagebox.showerror(titulo, mensaje)

    @staticmethod
    def confirmar(titulo, mensaje):
        return messagebox.askyesno(titulo, mensaje)

    @staticmethod
    def mostrar_advertencia(titulo, mensaje):
        messagebox.showwarning(titulo, mensaje)
