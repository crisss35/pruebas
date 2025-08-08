
numeros = [2, 5, 1, 32, 76, 88, 3, 6]

#* Ordenas la lista, reverse para dejarla al reves
# numeros.sort(reverse=True)

#* Devuelve una nueva lista sin afectar la original
numeros2 = sorted(numeros, reverse=True)
print(numeros)
print(numeros2)

usuarios = [["Cristhoper", 7], ["Nicolas", 1], ["Alejandro", 5]]


#* Con el lambda accedo al segundo elemento del listado
#* Permite ejecutar otras operaciones sin la necesidad de crear una funcion
usuarios.sort(key=lambda el: el[1], reverse=True)
print(usuarios)