class Contacto():

    def __init__(self, conexion):
        self.db = conexion

    def listar(self):
        query = """select c.idcontactos, c.nombre, c.correo, c.direccion, g.nombre
                   from contactos c
                   inner join grupos g on c.idgrupos = g.idgrupos
                   order by c.idcontactos"""
        return self.db.consultar(query)