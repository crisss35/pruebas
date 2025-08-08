
# lista = ["perro", "gato", "hamster", "conejo", "leon", "tigre", "tiburon", "ballena", "guepardo", "cebra", "jirafa"]

# lista[0] = "erizo"

#* 1: Empieza desde la posicion 1 (gato), 
#* 2: Detente en la posicion 5 (desde el 5 ignora todo)
#* 2: Ve de 3 en 3
# print(lista[::3])
# lista[1::3] #* Similar pero evaluara todo el arreglo dando saltos de 3 en 3
# lista[::3] #* Evalua todos desde el primero y dando tres saltos

# numeros = list(range(21))

# #* Numeros pares: empieza desde el primer indice y salta de dos en dos
# print(numeros[::2])

# #* Numeros impares: empieza desde el 1 y salta de dos en dos 1, 3, 5...
# print(numeros[1::2]) 

# numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]

#* Lo clasico para obtener las posiciones
# primero = numeros[0]
# segundo = numeros[1]
# tercero = numeros[2]

#* Una version mas corta, *otros tiene el resto de elementos, el * sirve para eso
# primero, segundo, *otros, penultimo, ultimo = numeros
# print(primero, segundo, otros, penultimo, ultimo)

mascotas = ["Pelusa", "Wolfgang", "Pulga", "Pulga", "Felipe", "Pulga"]

#* enumerate para obtener los indices para cada elemento
# for indice, mascota in enumerate(mascotas):
#     print(indice, mascota)

#* Buscar elementos en el arreglo


# print(mascotas.count("Pulga")) #* Cuantas veces se repire el elemento
# if "Pulga" in mascotas :
#     print(mascotas.index("Pulga"))
# else:
#     print("No esta")

# print(mascotas.index("Pulga"))
 #* Insertar en una posicion especifica, se moveran los demas items
mascotas.insert(1, "Firulais")
mascotas.append("Flopy") #* Insertar al final del arreglo
#* .remove("Flopy") para eliminar 
#* .pop() tambien sirve, este borra el ultimo a menos que le pase un argumento
#* del tanbien sirve, seria del mascotas["Flopy"]
repetidos = {}

for mascota in mascotas:
    
    if mascota in repetidos: #* Si ya esta se agrega 1
        repetidos[mascota] += 1
    else: #* Si no esta se agrega la mascota por primera ves
        repetidos[mascota] = 1


for mascota, conteo in repetidos.items():
    if conteo == 1:
        print(f"{mascota} se repitio {conteo} vez")    
    else:
        print(f"{mascota} se repitio {conteo} veces")    
    
arreglo_limpio = []
for mascota in mascotas:
    if mascota not in arreglo_limpio:
        arreglo_limpio.append(mascota)
    else:
        print(f"{mascota} ya fue agregado")
print(arreglo_limpio)