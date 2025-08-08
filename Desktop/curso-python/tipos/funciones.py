
# def funcionVacia():
#     print("No hay nada")

# def serie(titulo, pais):
#     return f"{titulo} es una serie de {pais}"


# def operaciones(a):

#     def sumar(b):
#         return a + b

#     resultado = sumar(5)
#     return resultado

# funcionVacia()

# obtenerSerie = serie("El chavo del 8", "Mexico")
# print(obtenerSerie)

# print(operaciones(5))

# nombre = "Cristhoper"
# print(nombre[0]) # Imprime C

# if(nombre[0] == "C"):
#     print("Existe")
# else:
#     print("No esta")

# def obtenerNumero(a, b):
#     if not isinstance(a, str) or not isinstance(b, str):
#         raise TypeError("Solo se permiten cadenas de texto (str).")
    
#     contador = 0
#     for numero in range(1, 101):
#         if numero % 3 == 0 and numero % 5 == 0:
#             print(f"{a} y {b}")
#         elif numero % 5 == 0:
#             print(b)
#         elif numero % 3 == 0:
#             print(a)
#         else:
#             print(numero)
#             contador += 1

# print(obtenerNumero("Texto 1", "Texto 2"))

# lista = [1, 2, 3, 4, 5]
# diccionario = {"usuario": "Cristhoper", "cargo": "Desarrollador", "edad": 25}
# conjunto = {1, 2, 3, 4, 5}
# tupla = (1, 2, 3, 4, 5)

# lista.append(6)
# lista.remove(2)
# lista.count(3)
# diccionario["pais"] = "Chile"

def salir_sistema(respuesta):

    if respuesta.lower() == "si":
        print("Saliendo del sistema...")
        exit()
    elif respuesta.lower() == "no":
        print("Regresando al menu principal...")
        sistema_contactos()

def agregar_contacto():
    print("Agregar contacto")
    nombre = str(input("Ingrese el nombre del contacto: "))
    

    while True:
        telefono = input("Ingrese el telefono del contacto: ")
        if telefono.isdigit():
            numero = int(telefono)

            if len(str(numero)) > 11 or len(str(numero)) < 11:
                print("Error: El numero debe tener un maximo de 11 digitos")
            else:
                contactos[nombre] = {"telefono": numero}
                print("Se agrego el contacto")
                print("------ Lista de contactos actualizada ------")
                for nombre, datos in contactos.items():
                    print(f"{nombre}: {datos['telefono']}")

                salir = input("¿Desea salir del sistema? (si/no): ")
                salir_sistema(salir)
                break
        else:
            print("Error: Solo se permiten números. Intente de nuevo.")

    

def borrar_contacto():
    print("Borrar contacto")
    while True:
        nombre = str(input("Ingrese el nombre del contacto a borrar: "))
        if nombre in contactos:
            del contactos[nombre]
            print(f"Se elimino el contacto {nombre}.")

            print("------ Lista de contactos actualizada ------")

            for nombre, datos in contactos.items():
                print(f"{nombre}: {datos['telefono']}")

            salir = input("¿Desea salir del sistema? (si/no): ")
            salir_sistema(salir)
            break
        else:
            print("El contacto no existe / no se encuentra en la agenda")

def actualizar_contacto():
    print("Actualizar contacto")
    nombre = str(input("Ingrese el nombre del contacto a actualizar: "))

    dato = input("Que dato deseas actualizar? 1: Nombre, 2: Telefono: ")
    if dato == "1":
        while True:
            nuevo_nombre = str(input("Ingresa el nuevo nombre: "))
            if nombre not in contactos:
                print(f"El contacto '{nombre}' no existe.")
            elif nuevo_nombre in contactos:
                print("El nuevo nombre ya existe. No se puede actualizar.")
            else:
                contactos[nuevo_nombre] = contactos.pop(nombre)
                print(f"Se actualizo el nombre de {nombre} a {nuevo_nombre}.")
                
                print("------ Lista de contactos actualizada ------")

                for nombre, datos in contactos.items():
                    print(f"{nombre}: {datos['telefono']}")

                salir = input("¿Desea salir del sistema? (si/no): ")
                salir_sistema(salir)
                break
    elif dato == "2":
        while True:
            nuevo_telefono = input("Ingrese el nuevo telefono: ")
            if nuevo_telefono.isdigit():
                contactos[nombre]["telefono"] = int(nuevo_telefono)
                print(f"Se actualizo el telefono de {nombre}.")
                print("------ Lista de contactos actualizada ------")

                for nombre, datos in contactos.items():
                    print(f"{nombre}: {datos['telefono']}")

                salir = input("¿Desea salir del sistema? (si/no): ")
                salir_sistema(salir)
                break
            else:
                print("Error: Solo se permiten números. Intente de nuevo.")

def buscar_contacto():
    print("Buscar contacto")
    while True:
        nombre = str(input("Ingrese el nombre del contacto a buscar: "))
        if nombre in contactos:
            print(f"Se encontraron registros: {nombre} {contactos[nombre]['telefono']}")

            salir = input("¿Desea salir del sistema? (si/no): ")
            salir_sistema(salir)
            break
        else:
            print("El contacto no existe / no se encuentra en la agenda")    



contactos = {
    "Cristhoper": {"telefono": "91123456789"},
    "Samuel": {"telefono": "91587654321"}
}

def sistema_contactos():
    print("Bienvenido al sistema de agenda de contactos")

    print("--- Selecciona una opcion ---")
    print("1. Agregar contacto")
    print("2. Borrar contacto")
    print("3. Actualizar contacto")
    print("4. Buscar contacto")
    print("5. Listar contactos")
    print("6. Salir del sistema")

    opcion = input("Ingresa una opcion: ")

    if opcion.isdigit():
        opcion = int(opcion)
    else:
        print("Error: Debe ingresar un numero.")
        return sistema_contactos()
    
    match opcion:
        case 1:
            agregar_contacto()

        case 2:
            borrar_contacto()

        case 3:
            actualizar_contacto()

        case 4:
            buscar_contacto()

        case 5:
            print("------ Lista de contactos ------")
            for nombre, datos in contactos.items():
                print(f"{nombre}: {datos['telefono']}")

            salir = input("¿Desea salir del sistema? (si/no): ")
            salir_sistema(salir)
        case 6:
            salir = input("¿Desea salir del sistema? (si/no): ")
            salir_sistema(salir)

        case _:
            print("Opcion no valida, por favor intente de nuevo.")

# sistema_contactos()

