
import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from mysql.connector import Error
from modelos.telefono import Telefono
import estilo


class FrameTelefonos(ttk.Frame):

    def __init__(self, parent, conexion):
        super().__init__(parent)
        self.telefono = Telefono(conexion)
        self.id_telefono = 0
        self.contactos = {}

        self.lblNumero = ttk.Label(self, text="Numero:", font=estilo.FUENTE_ETIQUETA)
        self.lblNumero.place(x=30, y=15)

        self.txtNumero = ttk.Entry(self, width=25, font=estilo.FUENTE_ETIQUETA)
        self.txtNumero.place(x=30, y=40)

        self.lblTipo = ttk.Label(self, text="Tipo:", font=estilo.FUENTE_ETIQUETA)
        self.lblTipo.place(x=250, y=15)

        self.txtTipo = ttk.Entry(self, width=20, font=estilo.FUENTE_ETIQUETA)
        self.txtTipo.place(x=250, y=40)

        self.lblPrincipal = ttk.Label(self, text="¿Es principal?", font=estilo.FUENTE_ETIQUETA)
        self.lblPrincipal.place(x=450, y=15)

        self.cmbPrincipal = ttk.Combobox(
            self,
            width=10,
            font=estilo.FUENTE_ETIQUETA,
            state="readonly",
            values=("Sí", "No")
        )
        self.cmbPrincipal.place(x=450, y=40)

        self.lblContacto = ttk.Label(self, text="Contacto:", font=estilo.FUENTE_ETIQUETA)
        self.lblContacto.place(x=570, y=15)

        self.cmbContacto = ttk.Combobox(
            self,
            width=25,
            font=estilo.FUENTE_ETIQUETA,
            state="readonly"
        )
        self.cmbContacto.place(x=570, y=40)

        ttk.Button(self, text="Ingresar", command=self.insertar, bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=90)
        ttk.Button(self, text="Modificar", command=self.modificar, bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=90)
        ttk.Button(self, text="Eliminar", command=self.eliminar, bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=90)
        ttk.Button(self, text="Limpiar", command=self.limpiar, bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=90)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "numero", "tipo", "principal", "contacto"),
            show="headings",
            height=10
        )
        self.tabla.place(x=30, y=145)

        self.tabla.heading("id", text="ID")
        self.tabla.heading("numero", text="Numero")
        self.tabla.heading("tipo", text="Tipo")
        self.tabla.heading("principal", text="Principal")
        self.tabla.heading("contacto", text="Contacto")

        self.tabla.column("id", width=60, anchor="w")
        self.tabla.column("numero", width=150, anchor="w")
        self.tabla.column("tipo", width=120, anchor="w")
        self.tabla.column("principal", width=100, anchor="w")
        self.tabla.column("contacto", width=220, anchor="w")

        self.tabla.bind("<Double-1>", lambda e: self.seleccionarFila())

        self.cargarContactos()
        self.cargarDatos()

    def cargarContactos(self):
        datos = self.telefono.listar_contactos()

        self.contactos.clear()
        valores = []

        for dato in datos:
            descripcion = f"{dato[0]} - {dato[1]}"
            self.contactos[descripcion] = dato[0]
            valores.append(descripcion)

        self.cmbContacto["values"] = valores

    def cargarDatos(self):
        datos = self.telefono.listar()

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for dato in datos:
            self.tabla.insert("", "end", values=dato)

    def seleccionarFila(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_telefono = int(valores[0])

        self.txtNumero.delete(0, tk.END)
        self.txtNumero.insert(0, valores[1])

        self.txtTipo.delete(0, tk.END)
        self.txtTipo.insert(0, valores[2])

        if int(valores[3]) == 1:
            self.cmbPrincipal.set("Sí")
        else:
            self.cmbPrincipal.set("No")

        contacto = str(valores[4])

        for descripcion, idcontacto in self.contactos.items():
            if contacto.startswith(f"{idcontacto} - "):
                self.cmbContacto.set(descripcion)
                break

    def limpiar(self):
        self.txtNumero.delete(0, tk.END)
        self.txtTipo.delete(0, tk.END)
        self.cmbPrincipal.set("")
        self.cmbContacto.set("")
        self.id_telefono = 0

    def validar(self):
        numero = self.txtNumero.get().strip()
        tipo = self.txtTipo.get().strip()
        principal = self.cmbPrincipal.get()
        contacto = self.cmbContacto.get()

        if not numero:
            messagebox.showerror(message="No puede dejar el numero en blanco")
            return None

        if len(numero) > 45:
            messagebox.showerror(message="El numero no puede tener más de 45 caracteres")
            return None

        if not tipo:
            messagebox.showerror(message="No puede dejar el tipo en blanco")
            return None

        if not principal:
            messagebox.showerror(message="Debe seleccionar si el numero es principal")
            return None

        if not contacto:
            messagebox.showerror(message="Debe seleccionar un contacto")
            return None

        es_principal = 1 if principal == "Sí" else 0
        idcontacto = self.contactos[contacto]

        return numero, tipo, es_principal, idcontacto

    def insertar(self):
        datos = self.validar()

        if datos is None:
            return

        numero, tipo, es_principal, idcontacto = datos

        try:
            filas = self.telefono.insertar(numero, tipo, es_principal, idcontacto)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Telefono ingresado exitosamente")
        else:
            messagebox.showerror(message="Problemas al ingresar")

        self.limpiar()
        self.cargarDatos()

    def modificar(self):
        if self.id_telefono == 0:
            messagebox.showerror(message="Debe seleccionar un telefono de la tabla para modificar")
            return

        datos = self.validar()

        if datos is None:
            return

        numero, tipo, es_principal, idcontacto = datos

        try:
            filas = self.telefono.actualizar(
                self.id_telefono,
                numero,
                tipo,
                es_principal,
                idcontacto
            )
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Telefono modificado exitosamente")
        else:
            messagebox.showinfo(message="No se realizaron cambios en el telefono")

        self.limpiar()
        self.cargarDatos()

    def eliminar(self):
        if self.id_telefono == 0:
            messagebox.showerror(message="Debe seleccionar un telefono de la tabla para eliminar")
            return

        numero = self.txtNumero.get().strip()

        confirmar = messagebox.askyesno(
            title="Confirmar eliminación",
            message=f"¿Desea eliminar el telefono '{numero}'?"
        )

        if not confirmar:
            return

        try:
            filas = self.telefono.eliminar(self.id_telefono)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Telefono eliminado exitosamente")
        else:
            messagebox.showerror(message="Problemas al eliminar")

        self.limpiar()
        self.cargarDatos()
