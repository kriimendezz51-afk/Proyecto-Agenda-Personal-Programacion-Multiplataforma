import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from mysql.connector import Error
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

        ttk.Button(self, text="Ingresar", command=self.insertar, bootstyle=estilo.BOOTSTYLE_INGRESAR).place(x=30, y=150)
        ttk.Button(self, text="Modificar", command=self.modificar, bootstyle=estilo.BOOTSTYLE_MODIFICAR).place(x=150, y=150)
        ttk.Button(self, text="Eliminar", command=self.eliminar, bootstyle=estilo.BOOTSTYLE_ELIMINAR).place(x=270, y=150)
        ttk.Button(self, text="Limpiar", command=self.limpiar, bootstyle=estilo.BOOTSTYLE_LIMPIAR).place(x=390, y=150)
        ttk.Button(self, text="Buscar", command=self.buscar, bootstyle=estilo.BOOTSTYLE_BUSCAR).place(x=510, y=150)

        self.tabla = ttk.Treeview(
            self,
            columns=("id", "nombre", "correo", "direccion", "grupo"),
            show="headings",
            height=5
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

        self.lblResultados = ttk.Label(self, text="Resultado de la búsqueda:", font=estilo.FUENTE_ETIQUETA)
        self.lblResultados.place(x=30, y=390)

        self.tablaBusqueda = ttk.Treeview(
            self,
            columns=("contacto", "grupo", "nota", "fecha"),
            show="headings",
            height=5
        )
        self.tablaBusqueda.place(x=30, y=415)

        self.tablaBusqueda.heading("contacto", text="Contacto")
        self.tablaBusqueda.heading("grupo", text="Grupo")
        self.tablaBusqueda.heading("nota", text="Nota")
        self.tablaBusqueda.heading("fecha", text="Fecha")

        self.tablaBusqueda.column("contacto", width=180, anchor="w")
        self.tablaBusqueda.column("grupo", width=120, anchor="w")
        self.tablaBusqueda.column("nota", width=260, anchor="w")
        self.tablaBusqueda.column("fecha", width=110, anchor="w")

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

    def limpiar(self):
        self.txtNombre.delete(0, tk.END)
        self.txtCorreo.delete(0, tk.END)
        self.txtDireccion.delete(0, tk.END)
        self.cmbGrupo.set("")
        self.id_contacto = 0

        for fila in self.tablaBusqueda.get_children():
            self.tablaBusqueda.delete(fila)

    def validar(self):
        nombre = self.txtNombre.get().strip()
        correo = self.txtCorreo.get().strip()
        direccion = self.txtDireccion.get().strip()
        grupo = self.cmbGrupo.get()

        if not nombre or not correo or not direccion or not grupo:
            messagebox.showerror(message="No puede dejar ningún campo en blanco")
            return None

        if len(nombre) > 55:
            messagebox.showerror(message="El nombre no puede tener más de 55 caracteres")
            return None

        if len(correo) > 125:
            messagebox.showerror(message="El correo no puede tener más de 125 caracteres")
            return None

        if len(direccion) > 45:
            messagebox.showerror(message="La dirección no puede tener más de 45 caracteres")
            return None

        if "@" not in correo or "." not in correo:
            messagebox.showerror(message="El correo no tiene un formato válido")
            return None

        return nombre, correo, direccion, self.grupos[grupo]

    def insertar(self):
        datos = self.validar()

        if datos is None:
            return

        nombre, correo, direccion, idgrupo = datos

        try:
            if self.contacto.existe_correo(correo):
                messagebox.showerror(message="Ya existe un contacto con ese correo")
                return

            filas = self.contacto.insertar(nombre, correo, direccion, idgrupo)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Contacto ingresado exitosamente")
        else:
            messagebox.showerror(message="Problemas al ingresar")

        self.limpiar()
        self.cargarDatos()

    def modificar(self):
        if self.id_contacto == 0:
            messagebox.showerror(message="Debe seleccionar un contacto de la tabla para modificar")
            return

        datos = self.validar()

        if datos is None:
            return

        nombre, correo, direccion, idgrupo = datos

        try:
            if self.contacto.existe_correo(correo, self.id_contacto):
                messagebox.showerror(message="Ya existe otro contacto con ese correo")
                return

            filas = self.contacto.actualizar(self.id_contacto, nombre, correo, direccion, idgrupo)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Contacto modificado exitosamente")
        else:
            messagebox.showinfo(message="No se realizaron cambios en el contacto")

        self.limpiar()
        self.cargarDatos()

    def eliminar(self):
        if self.id_contacto == 0:
            messagebox.showerror(message="Debe seleccionar un contacto de la tabla para eliminar")
            return

        nombre = self.txtNombre.get().strip()

        try:
            total_notas = self.contacto.contar_notas(self.id_contacto)
            total_telefonos = self.contacto.contar_telefonos(self.id_contacto)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if total_notas > 0:
            messagebox.showwarning(
                title="No se puede eliminar",
                message=f"El contacto '{nombre}' tiene {total_notas} nota(s) asociada(s). Elimine primero sus notas."
            )
            return

        mensaje = f"¿Desea eliminar el contacto '{nombre}'?"
        if total_telefonos > 0:
            mensaje += f"\n\nAviso: este contacto tiene {total_telefonos} teléfono(s) asociado(s) que también se eliminarán."

        confirmar = messagebox.askyesno(title="Confirmar eliminación", message=mensaje)
        if not confirmar:
            return

        try:
            filas = self.contacto.eliminar(self.id_contacto)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        if filas > 0:
            messagebox.showinfo(message="Contacto eliminado exitosamente")
        else:
            messagebox.showerror(message="Problemas al eliminar")

        self.limpiar()
        self.cargarDatos()

    def buscar(self):
        nombre = self.txtNombre.get().strip()
        grupo = self.cmbGrupo.get()

        if not nombre and not grupo:
            messagebox.showerror(message="Escriba un nombre o elija un grupo para buscar")
            return

        if grupo:
            idgrupo = self.grupos[grupo]
        else:
            idgrupo = 0

        try:
            datos = self.contacto.buscar(nombre, idgrupo)
        except Error as e:
            messagebox.showerror(message=f"Error de base de datos: {e}")
            return

        for fila in self.tablaBusqueda.get_children():
            self.tablaBusqueda.delete(fila)

        if not datos:
            messagebox.showinfo(message="No se encontraron contactos con esos datos")
            return

        for dato in datos:
            self.tablaBusqueda.insert("", "end", values=dato)