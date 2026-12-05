import configparser
import mysql.connector
from mysql.connector import Error

class Conexion:
    def __init__(self):
        try:
            config = configparser.ConfigParser()
            config.read("config.ini", encoding="utf-8")
            self.conexion = mysql.connector.connect(
                user=config["mysql"]["user"],
                password=config["mysql"]["password"],
                host=config["mysql"]["host"],
                port=int(config["mysql"]["port"]),
                database=config["mysql"]["database"]
            )
        except (Error, KeyError) as e:
            self.conexion = None
            print("Error de conexion:", e)

    def consultar(self, sql, valores=()):
        self.conexion.ping(reconnect=True)
        cursor = self.conexion.cursor()
        cursor.execute(sql, valores)
        filas = cursor.fetchall()
        self.conexion.commit()
        cursor.close()
        return filas

    def ejecutar(self, sql, valores=()):
        self.conexion.ping(reconnect=True)
        cursor = self.conexion.cursor()
        cursor.execute(sql, valores)
        self.conexion.commit()
        filas = cursor.rowcount
        cursor.close()
        return filas