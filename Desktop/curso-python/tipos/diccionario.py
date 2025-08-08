
#* Una consulta a la base de datos suele ser devuelta como un diccionario en python

punto = {"x": 25, "y": 50}

punto["z"] = 45

print(punto.get("x"))
del punto["x"]

print(punto)

for valor in punto:
    print(valor, punto[valor])

for valor in punto.items():
    print(valor)

for llave, valor in punto.items():
    print(llave, valor)


usuarios = [
    {"id": 1, "nombre": "Cristhoper"},
    {"id": 2, "nombre": "Vargas"},
    {"id": 3, "nombre": "Nicolas"},
    {"id": 4, "nombre": "Carrasco"},
]

for usuario in usuarios:
    print(usuario["nombre"])