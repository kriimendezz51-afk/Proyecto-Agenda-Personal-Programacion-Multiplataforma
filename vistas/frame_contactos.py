import tkinter as tk
import ttkbootstrap as ttk
from modelos.contacto import Contacto
import estilo


class FrameContactos(ttk.Frame):

    def __init__(self, parent, conexion):
        super().__init__(parent)
        self.contacto = Contacto(conexion)
        self.id_contacto = 0
        self.grupos = {} 

        self.lblNombre = ttk.Label(self, text="Nombre:", font=estilo.FUENTE_ETIQUETA)
        self.lblNombre.place(x=30, y=15)
        self.txtNombre = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtNombre.place(x=30, y=40)

        self.lblCorreo = ttk.Label(self, text="Correo:", font=estilo.FUENTE_ETIQUETA)
        self.lblCorreo.place(x=360, y=15)
        self.txtCorreo = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtCorreo.place(x=360, y=40)

        self.lblDireccion = ttk.Label(self, text="Dirección:", font=estilo.FUENTE_ETIQUETA)
        self.lblDireccion.place(x=30, y=80)
        self.txtDireccion = ttk.Entry(self, width=30, font=estilo.FUENTE_ETIQUETA)
        self.txtDireccion.place(x=30, y=105)

        self.lblGrupo = ttk.Label(self, text="Grupo:", font=estilo.FUENTE_ETIQUETA)
        self.lblGrupo.place(x=360, y=80)
        self.cmbGrupo = ttk.Combobox(self, state="readonly", width=30, font=estilo.FUENTE_ETIQUETA)
        self.cmbGrupo.place(x=360, y=105)

        ttk.Button(self, text="Ingresar", bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=150)
        ttk.Button(self, text="Modificar", bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=150)
        ttk.Button(self, text="Eliminar", bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=150)
        ttk.Button(self, text="Limpiar", bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=150)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "nombre", "correo", "direccion", "grupo"),
            show="headings",
            height=10
        )
        self.tabla.place(x=30, y=205)

        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("correo", text="Correo")
        self.tabla.heading("direccion", text="Dirección")
        self.tabla.heading("grupo", text="Grupo")

        self.tabla.column("id", width=50, anchor="w")
        self.tabla.column("nombre", width=160, anchor="w")
        self.tabla.column("correo", width=190, anchor="w")
        self.tabla.column("direccion", width=190, anchor="w")
        self.tabla.column("grupo", width=110, anchor="w")

        self.tabla.bind("<Double-1>", lambda e: self.seleccionarFila())

        self.cargarGrupos()  
        self.cargarDatos()

    def cargarGrupos(self):
        datos = self.contacto.listar_grupos()

        self.grupos = {}
        for idgrupo, nombre in datos:
            self.grupos[nombre] = idgrupo

        self.cmbGrupo["values"] = list(self.grupos.keys())

    def cargarDatos(self):
        datos = self.contacto.listar()

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for dato in datos:
            self.tabla.insert("", "end", values=dato)

    def seleccionarFila(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_contacto = int(valores[0])
        self.txtNombre.delete(0, tk.END)
        self.txtNombre.insert(0, valores[1])
        self.txtCorreo.delete(0, tk.END)
        self.txtCorreo.insert(0, valores[2])
        self.txtDireccion.delete(0, tk.END)
        self.txtDireccion.insert(0, valores[3])
        self.cmbGrupo.set(valores[4]) 