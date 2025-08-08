from functools import reduce

# for numero in range(1, 101):
#     if numero % 3 == 0 and numero % 5 == 0:
#         print("Fizzbuzz")
#     elif numero % 5 == 0:
#         print("Buzz")
#     elif numero % 3 == 0:
#         print("Fizz")
#     else:
#         print(numero)

# def numero_primo():
#     for index in range(2, 101): #* Evaluo numeros desde el 2 hasta el 100
#         es_primo = True #* Valor por defecto
#         for n in range(2, index): #* Evaluar todos los numeros desde un rango de 2 inicial
#             if index % n == 0: #* Si el numero tiene es divisible por otros numeros no es primo
#                 es_primo = False
        
#         if(es_primo):
#             print(index, "es numero primo")
#         else:
#             print(index, "no es numero primo")


# numero_primo()


# sumar = lambda valor1, valor2: valor1 + valor2
# print(sumar(1, 2))

# def sumar_tres(value):
#     return lambda valor1, valor2: valor1 + valor2 + value

# print(sumar_tres(1)(2, 3))

# def sumar_diez():
#     def agregar(value):
#         return value + 10
#     return agregar


# sumar = sumar_diez()
# print(sumar(5))

numeros = [2, 5, 10, 21, 30]

def multiplicar_dos(numero):
    return numero * 2

# #* Aplicar una funcion a un iterable, devuelve un nuevo iterable
# print(list(map(lambda numero: numero * 2, numeros)))

def mayor_diez(numero):
    if numero > 10:
        return True
    return False
    
#* Los que no cumplen la condicion seran eliminados del arreglo
# print(list(filter(lambda numero: numero > 10, numeros)))

def sumar_dos(valor1, valor2):
    print(valor1)
    print(valor2)
    return valor1 + valor2


print(reduce(sumar_dos, numeros))