
# lista1 = [1, 2, 3, 4]

# lista2 = [5, 6]

# combinada = ["Hola", *lista1, "Mundo", *lista2, "Cristhoper"]

# print(combinada)

punto1 = { "x": 19, "y": "hola" }
punto2 = { "y": 15 } #* Si la clave se repite se sobrescribira

nuevoPunto = {**punto1, "lala": "hola mundo", **punto2, "z": "mundo"} 

print(nuevoPunto)