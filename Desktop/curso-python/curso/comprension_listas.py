
lista_original = [35, 24, 62, 52, 30, 30, 17]

def sumar_cinco(numero):
    return numero + 5


lista = [sumar_cinco(i) for i in range(8)]
print(lista)