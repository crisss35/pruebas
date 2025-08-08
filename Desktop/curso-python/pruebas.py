
from conexion import conectar

mysql = conectar()

cursor = mysql.cursor()



nombre = "Cristhoper"
apellido_p = "Vargas"
apellido_m = "Carrasco"

#* Similar al ? y bind_param en php """ para consultas grandes
#* %s aplica como placeholder para todo (strings, ints, floats, etc)
query = """INSERT INTO trabajadores (nombre, apellido_paterno, apellido_materno) VALUES (%s, %s, %s)"""

#* Para pasar los datos que se ingresaran en mysql podria usar tuplas ya que no cambiaran los parametros
# datos = (nombre, apellido_p, apellido_m)
# cursor.execute(query, datos) #* ejecutar la consulta y pasar los parametros
# mysql.commit() #* Confirmar la insercion

# #* Obtener la cantidad de filas generadas
# if cursor.rowcount >= 1:
#     print("Se creo el registro")


query = ("SELECT * FROM trabajadores WHERE id = (%s)")
idTrabajador = [1] #* Puede ser lista o tupla

cursor.execute(query, idTrabajador)
resultados = cursor.fetchall() #* Obtener todos los registros
# resultados = cursor.fetchone() #* Obtener un solo registro

for resultado in resultados:
    print(resultado)

cursor.close()