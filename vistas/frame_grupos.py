import tkinter as tk
import ttkbootstrap as ttk
from modelos.grupo import Grupo
import estilo


class FrameGrupos(ttk.Frame):

    def __init__(self, parent, conexion):
        super().__init__(parent)
        self.grupo = Grupo(conexion)
        self.id_grupo = 0

        self.lblNombre = ttk.Label(self, text="Nombre del grupo:", font=estilo.FUENTE_ETIQUETA)
        self.lblNombre.place(x=30, y=15)
        self.txtNombre = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtNombre.place(x=30, y=40)

        ttk.Button(self, text="Ingresar", bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=90)
        ttk.Button(self, text="Modificar", bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=90)
        ttk.Button(self, text="Eliminar", bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=90)
        ttk.Button(self, text="Limpiar", bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=90)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "nombre"),
            show="headings",
            height=10
        )
        self.tabla.place(x=30, y=145)

        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")

        self.tabla.column("id", width=80, anchor="w")
        self.tabla.column("nombre", width=300, anchor="w")

        self.tabla.bind("<Double-1>", lambda e: self.seleccionarFila())

        self.cargarDatos()

    def cargarDatos(self):
        datos = self.grupo.listar()

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for dato in datos:
            self.tabla.insert("", "end", values=dato)

    def refrescar(self):
        self.cargarDatos()

    def seleccionarFila(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_grupo = int(valores[0])
        self.txtNombre.delete(0, tk.END)
        self.txtNombre.insert(0, valores[1])