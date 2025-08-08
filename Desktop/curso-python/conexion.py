import mysql.connector
from mysql.connector import errorcode


def conectar():

    try:
        conexion = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "python"
        )

        if conexion:
            return conexion

    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Error de conexion", err)
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("La base de datos no existe")
        else:
            print("Error", err)
        return None

