
#* Tuplas: Cuando no se requiera modificar los elementos, no lo permitira
numeros = (1, 2, 3) + (4, 5, 6)

punto = tuple([1, 2])
print(punto)

menos_numeros = numeros[:2]
print(menos_numeros)

primero, segundo, *otros = numeros
print(primero, segundo, otros)

for n in numeros:
    print(n)

#* Crear una lista en base a la tupla, esa si se puede modificar
lista_numeros = list(numeros)
lista_numeros[0] = 0
print(lista_numeros)