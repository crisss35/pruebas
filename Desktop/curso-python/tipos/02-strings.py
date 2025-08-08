
nombre_curso = "Curso de Python"
descripcion = """Este es un curso de Python que cubre los fundamentos del lenguaje."""

# https://www.python.org/
""" Introduccion a Python """

# usuario = "Cristhoper"
# rol = "Trabajador"
# contraseña = "123456"

# #* Esto es un diccionario, similar a los objetos de javascript
# usuario = {
#     "usuario": usuario,
#     "contraseña": contraseña,
#     "rol": rol
# }

# print(usuario["contraseña"])

# if rol == "Administrador":
#     print("Bienvenido")
# elif rol == "Trabajador":
#     print("No tienes los permisos necesarios")
# else:
#     print("No tienes acceso al sistema")


# match rol:
#     case "Administrador":
#         print("Bienvenido")
#     case "Trabajador":
#         print("No tienes los permisos necesarios")
#     case _: # Valor por defecto
#         print("No tienes acceso al sistema")

numeros = range(10, 55)
# print(len(numeros))

# for numero in numeros:
#     if numero == 16:
#         continue # Numero 16
#     elif numero % 2:
#         print(f"{numero} es par")
#     else:
#         print(f"{numero} es impar")

# print(10 == 3)

def evaluar(value, arreglo):
    for item in arreglo:
        if value is item or value == item:
            print(value, "esta en el arreglo")
            return True
    print(value, "no esta en el arreglo")
    return False


evaluar(20, range(1, 20))