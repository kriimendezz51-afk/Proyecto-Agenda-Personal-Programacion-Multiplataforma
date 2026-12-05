class Contacto():

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        query = """select c.idcontactos, c.nombre, c.correo, c.direccion, g.nombre
                   from contactos c
                   inner join grupos g on c.idgrupos = g.idgrupos
                   order by c.idcontactos"""
        return self.db.consultar(query)

    def listar_grupos(self):
        query = "select idgrupos, nombre from grupos order by nombre"
        return self.db.consultar(query)

    def existe_correo(self, correo, id_excluir=0):
        query = "select idcontactos from contactos where correo = %s and idcontactos <> %s"
        valores = (correo, id_excluir)
        resultado = self.db.consultar(query, valores)
        return len(resultado) > 0

    def insertar(self, nombre, correo, direccion, idgrupo):
        query = "insert into contactos(nombre, correo, direccion, idgrupos) values(%s, %s, %s, %s)"
        valores = (nombre, correo, direccion, idgrupo)
        return self.db.ejecutar(query, valores)

    def actualizar(self, idcontacto, nombre, correo, direccion, idgrupo):
        query = "update contactos set nombre = %s, correo = %s, direccion = %s, idgrupos = %s where idcontactos = %s"
        valores = (nombre, correo, direccion, idgrupo, idcontacto)
        return self.db.ejecutar(query, valores)

    def eliminar(self, idcontacto):
        query = "delete from contactos where idcontactos = %s"
        valores = (idcontacto,)
        return self.db.ejecutar(query, valores)

    def contar_notas(self, idcontacto):
        query = "select count(*) from notas where idcontactos = %s"
        valores = (idcontacto,)
        resultado = self.db.consultar(query, valores)
        return resultado[0][0]

    def contar_telefonos(self, idcontacto):
        query = "select count(*) from telefonos where idcontactos = %s"
        valores = (idcontacto,)
        resultado = self.db.consultar(query, valores)
        return resultado[0][0]

    def buscar(self, nombre, idgrupo=0):
        query = """select c.nombre, g.nombre, ifnull(n.texto, ''), ifnull(n.fecha, '')
                   from contactos c
                   inner join grupos g on c.idgrupos = g.idgrupos
                   left join notas n on c.idcontactos = n.idcontactos
                   where c.nombre like %s
                   and (g.idgrupos = %s or %s = 0)
                   order by c.nombre, n.fecha"""
        valores = ("%" + nombre + "%", idgrupo, idgrupo)
        return self.db.consultar(query, valores)