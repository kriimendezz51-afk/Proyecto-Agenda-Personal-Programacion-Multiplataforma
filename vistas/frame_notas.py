
import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from datetime import datetime
from mysql.connector import Error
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
        self.lblFecha.place(x=280, y=15)

        self.txtFecha = ttk.Entry(self, width=20, font=estilo.FUENTE_ETIQUETA)
        self.txtFecha.place(x=280, y=40)

        self.lblContacto = ttk.Label(self, text="Contacto:", font=estilo.FUENTE_ETIQUETA)
        self.lblContacto.place(x=480, y=15)

        self.cmbContacto = ttk.Combobox(
            self,
            width=25,
            font=estilo.FUENTE_ETIQUETA,
            state="readonly"
        )
        self.cmbContacto.place(x=480, y=40)

        ttk.Button(self, text="Ingresar", command=self.insertar, bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=90)
        ttk.Button(self, text="Modificar", command=self.modificar, bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=90)
        ttk.Button(self, text="Eliminar", command=self.eliminar, bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=90)
        ttk.Button(self, text="Limpiar", command=self.limpiar, bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=90)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "texto", "fecha", "contacto"),
            show="headings",
            height=10
        )
        self.tabla.place(x=30, y=145)

        self.tabla.heading("id", text="ID")
        self.tabla.heading("texto", text="Texto")
        self.tabla.heading("fecha", text="Fecha")
        self.tabla.heading("contacto", text="Contacto")

        self.tabla.column("id", width=80, anchor="w")
        self.tabla.column("texto", width=250, anchor="w")
        self.tabla.column("fecha", width=120, anchor="w")
        self.tabla.column("contacto", width=200, anchor="w")

        self.tabla.bind("<Double-1>", lambda e: self.seleccionarFila())

        self.cargarContactos()
        self.cargarDatos()

    def cargarContactos(self):
        datos = self.nota.listar_contactos()

        self.contactos.clear()
        valores = []

        for dato in datos:
            descripcion = f"{dato[0]} - {dato[1]}"
            self.contactos[descripcion] = dato[0]
            valores.append(descripcion)

        self.cmbContacto["values"] = valores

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

        contacto = str(valores[3])

        for descripcion, idcontacto in self.contactos.items():
            if contacto.startswith(f"{idcontacto} - "):
                self.cmbContacto.set(descripcion)
                break

    def limpiar(self):
        self.txtTexto.delete(0, tk.END)
        self.txtFecha.delete(0, tk.END)
        self.cmbContacto.set("")
        self.id_nota = 0

    def validar(self):
        texto = self.txtTexto.get().strip()
        fecha = self.txtFecha.get().strip()
        contacto = self.cmbContacto.get()

        if not texto:
            messagebox.showerror(message="No puede dejar el texto en blanco")
            return None

        if len(texto) > 150:
            messagebox.showerror(message="El texto no puede tener más de 150 caracteres")
            return None

        if not fecha:
            messagebox.showerror(message="Debe ingresar una fecha")
            return None


        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(message="La fecha debe tener el formato YYYY-MM-DD")
            return None

        if not contacto:
            messagebox.showerror(message="Debe seleccionar un contacto")
            return None

        idcontacto = self.contactos[contacto]

        return texto, fecha, idcontacto

    def insertar(self):
        datos = self.validar()

        if datos is None:
            return

        texto, fecha, idcontacto = datos

        try:
            filas = self.nota.insertar(texto, fecha, idcontacto)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Nota ingresada exitosamente")
        else:
            messagebox.showerror(message="Problemas al ingresar")

        self.limpiar()
        self.cargarDatos()

    def modificar(self):
        if self.id_nota == 0:
            messagebox.showerror(message="Debe seleccionar una nota de la tabla para modificar")
            return

        datos = self.validar()

        if datos is None:
            return

        texto, fecha, idcontacto = datos

        try:
            filas = self.nota.actualizar(self.id_nota, texto, fecha, idcontacto)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Nota modificada exitosamente")
        else:
            messagebox.showinfo(message="No se realizaron cambios en la nota")

        self.limpiar()
        self.cargarDatos()

    def eliminar(self):
        if self.id_nota == 0:
            messagebox.showerror(message="Debe seleccionar una nota de la tabla para eliminar")
            return

        texto = self.txtTexto.get().strip()

        confirmar = messagebox.askyesno(
            title="Confirmar eliminación",
            message=f"¿Desea eliminar la nota '{texto}'?"
        )

        if not confirmar:
            return

        try:
            filas = self.nota.eliminar(self.id_nota)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Nota eliminada exitosamente")
        else:
            messagebox.showerror(message="Problemas al eliminar")

        self.limpiar()
        self.cargarDatos()
