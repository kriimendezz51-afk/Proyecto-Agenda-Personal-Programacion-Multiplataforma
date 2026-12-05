import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from mysql.connector import Error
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

        ttk.Button(self, text="Ingresar", command=self.insertar, bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=90)
        ttk.Button(self, text="Modificar", command=self.modificar, bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=90)
        ttk.Button(self, text="Eliminar", command=self.eliminar, bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=90)
        ttk.Button(self, text="Limpiar", command=self.limpiar, bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=90)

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

    def seleccionarFila(self):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        valores = self.tabla.item(seleccion[0], "values")

        self.id_grupo = int(valores[0])
        self.txtNombre.delete(0, tk.END)
        self.txtNombre.insert(0, valores[1])

    def limpiar(self):
        self.txtNombre.delete(0, tk.END)
        self.id_grupo = 0

    def validar(self):
        nombre = self.txtNombre.get().strip()

        if not nombre:
            messagebox.showerror(message="No puede dejar el nombre en blanco")
            return None

        if len(nombre) > 65:
            messagebox.showerror(message="El nombre no puede tener más de 65 caracteres")
            return None

        return nombre

    def insertar(self):
        nombre = self.validar()

        if nombre is None:
            return

        try:
            if self.grupo.existe_nombre(nombre):
                messagebox.showerror(message="Ya existe un grupo con ese nombre")
                return

            filas = self.grupo.insertar(nombre)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Grupo ingresado exitosamente")
        else:
            messagebox.showerror(message="Problemas al ingresar")

        self.limpiar()
        self.cargarDatos()

    def modificar(self):
        if self.id_grupo == 0:
            messagebox.showerror(message="Debe seleccionar un grupo de la tabla para modificar")
            return

        nombre = self.validar()

        if nombre is None:
            return

        try:
            if self.grupo.existe_nombre(nombre, self.id_grupo):
                messagebox.showerror(message="Ya existe otro grupo con ese nombre")
                return

            filas = self.grupo.actualizar(self.id_grupo, nombre)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Grupo modificado exitosamente")
        else:
            messagebox.showinfo(message="No se realizaron cambios en el grupo")

        self.limpiar()
        self.cargarDatos()

    def eliminar(self):
        if self.id_grupo == 0:
            messagebox.showerror(message="Debe seleccionar un grupo de la tabla para eliminar")
            return

        nombre = self.txtNombre.get().strip()

        try:
            total_contactos = self.grupo.contar_contactos(self.id_grupo)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if total_contactos > 0:
            messagebox.showwarning(
                title="No se puede eliminar",
                message=f"El grupo '{nombre}' tiene {total_contactos} contacto(s) asociado(s). Cambie o elimine primero esos contactos."
            )
            return

        confirmar = messagebox.askyesno(title="Confirmar eliminación", message=f"¿Desea eliminar el grupo '{nombre}'?")
        if not confirmar:
            return

        try:
            filas = self.grupo.eliminar(self.id_grupo)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Grupo eliminado exitosamente")
        else:
            messagebox.showerror(message="Problemas al eliminar")

        self.limpiar()
        self.cargarDatos()