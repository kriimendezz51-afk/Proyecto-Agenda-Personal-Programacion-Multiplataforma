class Nota():

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        query = """select n.idnotas, n.texto, n.fecha,
                          concat(c.idcontactos, ' - ', c.nombre)
                   from notas n
                   inner join contactos c
                   on n.idcontactos = c.idcontactos
                   order by n.idnotas"""
        return self.db.consultar(query)

    def listar_contactos(self):
        query = "select idcontactos, nombre from contactos order by nombre"
        return self.db.consultar(query)

    def insertar(self, texto, fecha, idcontacto):
        query = """insert into notas(texto, fecha, idcontactos)
                   values(%s, %s, %s)"""
        valores = (texto, fecha, idcontacto)
        return self.db.ejecutar(query, valores)

    def actualizar(self, idnota, texto, fecha, idcontacto):
        query = """update notas
                   set texto = %s, fecha = %s, idcontactos = %s
                   where idnotas = %s"""
        valores = (texto, fecha, idcontacto, idnota)
        return self.db.ejecutar(query, valores)

    def eliminar(self, idnota):
        query = "delete from notas where idnotas = %s"
        valores = (idnota,)
        return self.db.ejecutar(query, valores)
