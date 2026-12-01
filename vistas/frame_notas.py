import tkinter as tk
import ttkbootstrap as ttk
from modelos.nota import Nota
import estilo


class FrameNotas(ttk.Frame):

    def __init__(self, parent, conexion):
        super().__init__(parent)
        self.nota = Nota(conexion)
        self.id_nota = 0
        self.contactos = {}

        self.lblTexto = ttk.Label(self, text="Texto:", font=estilo.FUENTE_ETIQUETA)
        self.lblTexto.place(x=30, y=15)
        self.txtTexto = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtTexto.place(x=30, y=40)

        self.lblFecha = ttk.Label(self, text="Fecha:", font=estilo.FUENTE_ETIQUETA)
        self.lblFecha.place(x=360, y=15)
        self.txtFecha = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtFecha.place(x=360, y=40)

        self.lblContacto = ttk.Label(self, text="Contacto:", font=estilo.FUENTE_ETIQUETA)
        self.lblContacto.place(x=30, y=80)
        self.cmbContacto = ttk.Combobox(self, state="readonly", width=30, font=estilo.FUENTE_ETIQUETA)
        self.cmbContacto.place(x=30, y=105)

        ttk.Button(self, text="Ingresar", bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=150)
        ttk.Button(self, text="Modificar", bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=150)
        ttk.Button(self, text="Eliminar", bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=150)
        ttk.Button(self, text="Limpiar", bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=150)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "texto", "fecha", "contacto"),
            show="headings",
            height=10
        )
        self.tabla.place(x=30, y=205)

        self.tabla.heading("id", text="ID")
        self.tabla.heading("texto", text="Texto")
        self.tabla.heading("fecha", text="Fecha")
        self.tabla.heading("contacto", text="Contacto")

        self.tabla.column("id", width=50, anchor="w")
        self.tabla.column("texto", width=190, anchor="w")
        self.tabla.column("fecha", width=120, anchor="w")
        self.tabla.column("contacto", width=190, anchor="w")

        self.tabla.bind("<Double-1>", lambda e: self.seleccionarFila())

        self.cargarContactos()
        self.cargarDatos()

    def cargarContactos(self):
        datos = self.nota.listar_contactos()

        self.contactos = {}
        for idcontacto, nombre in datos:
            self.contactos[nombre] = idcontacto

        self.cmbContacto["values"] = list(self.contactos.keys())

    def cargarDatos(self):
        datos = self.nota.listar()

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for dato in datos:
            self.tabla.insert("", "end", values=dato)

    def seleccionarFila(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_nota = int(valores[0])
        self.txtTexto.delete(0, tk.END)
        self.txtTexto.insert(0, valores[1])
        self.txtFecha.delete(0, tk.END)
        self.txtFecha.insert(0, valores[2])
        self.cmbContacto.set(valores[3])
