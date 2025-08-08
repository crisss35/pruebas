
# saludo = "Hola"
# lenguaje = "Python"
# len(lenguaje) #* Numero de caracteres

# saludo += ' ' + lenguaje #* Concatenar
# saludo.find("H", 0, 3) #* Encontrar una subcadena segun el rango determinado
# saludo.lower()
# saludo.upper()
# saludo.capitalize()

# rut = "20.368.311-1"
# mensaje = rut.replace(".", "") #* Similar al str_replace de php, aca elimino los puntos del rut
# mensaje = saludo[1:5] #* Recortar parte de la cadena, desde la posicion 1 hasta el 5


# palabra = "Python"
# palabra2 = "Radar"
# palabra3 = "Caracteres"


# def letrasRepetidas(texto):
#     repetidas = dict()
#     contador = 0
#     for letra in texto:
#         if letra in repetidas:
#             if repetidas[letra] == 1:
#                 contador += 1
#             repetidas[letra] += 1
#         else:
#             repetidas[letra] = 1

#     print(repetidas)
#     print(contador)

# letrasRepetidas(palabra3)


# palabra1 = "Python"
# palabra2 = palabra1
# palabra2 = "Javascript"

# n1 = 10
# n2 = n1
# n2 = 15

# lista = [5, 6, 7]
# lista2 = lista
# lista2.append(8)

# print(lista)
# print(lista2)


def valor(v1, v2):
    originales = (v1, v2)
    print(f"Valores originales: {originales[0]}, {originales[1]}")

    v1 = v2
    v2 = v1

    if originales[0] != v1:
        print("V1 no conservo su valor original")
    else:
        print("V1 conservo su valor")

    if originales[1] != v2:
        print("V2 no conservo su valor original")
    else:
        print("V2 mantuvo su valor")

    return v1, v2 #* Retorna una tupla

a, b = valor(1, 2)
print("----- Resultados -----")
print(f"Variable v1: {a} \nVariable v2: {b}")

lista1 = {
    "Cristhoper": {"telefono": "91123456789"},
    "Samuel": {"telefono": "91587654321"}
}

lista2 = {
    "El chavo del 8": {"pais": "Mexico"},
    "Dragon Ball Z": {"pais": "Japon"}
}

def referencia(l1, l2):
    print("Lista 1: ", l1)
    print("Lista 2: ", l2)

    l1 = l2
    l2 = l1

    return l1, l2


c, d = referencia(lista1, lista2)
print(c)
print(d)
