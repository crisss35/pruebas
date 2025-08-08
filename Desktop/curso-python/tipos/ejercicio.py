

# numero = 0
# numero2 = 0

def inicio(numero = None):
    print("Bienvenido al sistema")
    print("Las operaciones son suma, resta, multi, div")
    print("Escribe salir para salir del sistema")


    if numero:
        operacion = input("Ingresa una operacion: ")

        if operacion.lower() == "salir":
            exit()

        numero2 = int(input("Ingresa el siguiente numero: "))
    else:
        numero = input("Ingresa un numero: ")

        if numero.lower() == "salir":
            exit()
        numero = int(numero)
        
        operacion = input("Ingresa una operacion (suma, resta, multi, div): ")

        if operacion.lower() == "salir":
            exit()
        
        numero2 = int(input("Ingresa el siguiente numero: "))
        
    match operacion:

        case "suma":
            numero += numero2
        
        case "resta":
            numero -= numero2
        
        case "multi":
            numero *= numero2
        
        case "div":
            if numero2 == 0:
                print("No se puede dividir en 0")
                return inicio(None)
            else:
                numero /= numero2

        case "salir":
            exit()

        case _:
            print("Operacion no valida")
            return inicio(None)

    print(f"El resultado es: {numero}")
    return inicio(numero)
    
# inicio()

# def saludar(nombre, apellido):
#     print("Hola Mundo")
#     print(f"Mi nombre es {nombre} {apellido}")


# saludar(nombre="Cristhoper", apellido="Vargas")

def sumar(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print(resultado)

# sumar(2, 5, 7)
# sumar(2, 5)
# sumar(2, 6, 8, 35, 15)

#* Keyword args
def get_products(**datos):
    print(datos["id"], datos["name"])

# #* Se pueden recibir varios argumentos, se retorna como un diccionario
# get_products(id="23", name="iPhone", desc="Esto es un Iphone")


def es_palindromo(texto):
    sin_espacios = texto.lower().replace(" ", "")
    texto_alreves = sin_espacios[::-1] #* : todos los elementos, -1 para la reversa

    return sin_espacios == texto_alreves


print(es_palindromo("Amo la paloma"))