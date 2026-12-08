class Telefono():

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        query = """select t.idtelefonos, t.numero, t.tipo,
                          t.es_principal,
                          concat(c.idcontactos, ' - ', c.nombre)
                   from telefonos t
                   inner join contactos c
                   on t.idcontactos = c.idcontactos
                   order by t.idtelefonos"""
        return self.db.consultar(query)

    def listar_contactos(self):
        query = "select idcontactos, nombre from contactos order by nombre"
        return self.db.consultar(query)

    def insertar(self, numero, tipo, es_principal, idcontacto):
        query = """insert into telefonos(numero, tipo, es_principal, idcontactos)
                   values(%s, %s, %s, %s)"""
        valores = (numero, tipo, es_principal, idcontacto)
        return self.db.ejecutar(query, valores)

    def actualizar(self, idtelefono, numero, tipo, es_principal, idcontacto):
        query = """update telefonos
                   set numero = %s, tipo = %s,
                       es_principal = %s, idcontactos = %s
                   where idtelefonos = %s"""
        valores = (numero, tipo, es_principal, idcontacto, idtelefono)
        return self.db.ejecutar(query, valores)

    def eliminar(self, idtelefono):
        query = "delete from telefonos where idtelefonos = %s"
        valores = (idtelefono,)
        return self.db.ejecutar(query, valores)
