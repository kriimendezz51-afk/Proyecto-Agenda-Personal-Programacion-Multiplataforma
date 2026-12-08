import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from modelos.conexion import Conexion
from vistas.frame_grupos import FrameGrupos
from vistas.frame_contactos import FrameContactos
from vistas.frame_notas import FrameNotas
from vistas.frame_telefonos import FrameTelefonos
import estilo

class App(ttk.Window):

    def __init__(self):
        super().__init__(themename=estilo.TEMA_VENTANA)
        self.title("Agenda de Contactos")
        self.geometry(f"{estilo.VENTANA_ANCHO}x{estilo.VENTANA_ALTO}")

        self.conexion = Conexion()

        if self.conexion.conexion is None:
            messagebox.showerror("Error", "No se pudo conectar a MySQL")
            self.destroy()
            return

        self.frame_inicio = ttk.Frame(self)
        ttk.Label(
            self.frame_inicio,
            text="Bienvenidos a la Agenda de Contactos",
            font=estilo.FUENTE_ETIQUETA
        ).pack(expand=True)

        self.frame_grupos = FrameGrupos(self, self.conexion)
        self.frame_contactos = FrameContactos(self, self.conexion)
        self.frame_notas = FrameNotas(self,self.conexion)
        self.frame_telefonos = FrameTelefonos(self,self.conexion)

        barra_menu = tk.Menu(self)
        barra_menu.add_command(label="Inicio", command=lambda: self.mostrar_frame(self.frame_inicio))
        barra_menu.add_command(label="Grupos", command=lambda: self.mostrar_frame(self.frame_grupos))
        barra_menu.add_command(label="Contactos", command=lambda: self.mostrar_frame(self.frame_contactos))
        barra_menu.add_command(label="notas", command=lambda: self.mostrar_frame(self.frame_notas))
        barra_menu.add_command(label="telefonos", command=lambda: self.mostrar_frame(self.frame_telefonos))
        self.config(menu=barra_menu)

        self.mostrar_frame(self.frame_inicio)

    def mostrar_frame(self, frame):
        for f in (self.frame_inicio, self.frame_grupos, self.frame_contactos, self.frame_notas, self.frame_telefonos):
            f.pack_forget()

        frame.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = App()
    if app.conexion.conexion is not None:
        app.mainloop()  