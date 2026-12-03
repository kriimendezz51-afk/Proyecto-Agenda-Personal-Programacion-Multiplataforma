class Grupo():

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        query = "select idgrupos, nombre from grupos order by idgrupos"
        return self.db.consultar(query)

    def existe_nombre(self, nombre, id_excluir=0):
        query = "select idgrupos from grupos where nombre = %s and idgrupos <> %s"
        valores = (nombre, id_excluir)
        resultado = self.db.consultar(query, valores)
        return len(resultado) > 0

    def insertar(self, nombre):
        query = "insert into grupos(nombre) values(%s)"
        valores = (nombre,)
        return self.db.ejecutar(query, valores)

    def actualizar(self, idgrupo, nombre):
        query = "update grupos set nombre = %s where idgrupos = %s"
        valores = (nombre, idgrupo)
        return self.db.ejecutar(query, valores)

    def eliminar(self, idgrupo):
        query = "delete from grupos where idgrupos = %s"
        valores = (idgrupo,)
        return self.db.ejecutar(query, valores)

    def contar_contactos(self, idgrupo):
        query = "select count(*) from contactos where idgrupos = %s"
        valores = (idgrupo,)
        resultado = self.db.consultar(query, valores)
        return resultado[0][0]