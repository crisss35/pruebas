import os


# cadena = "Hola mundo"
# print(cadena[::-1])

# texto = "Hola mundo, como estas. Estoy aprendiendo hola python, hola python."
# texto = texto.replace(",", "").replace(".", "").lower()
# print(texto)
# separar = texto.split()

# repetidos = {}

# for palabra in separar:
#     # print(palabra)
#     if palabra not in repetidos:
#         repetidos[palabra] = 1
#     elif palabra in repetidos:
#         repetidos[palabra] += 1


# for llave, valor in repetidos.items():
#     if valor == 1:
#         print(f"{llave} se repite {valor} vez")
#     elif valor > 1:
#         print(f"{llave} se repite {valor} veces")


# def calcular_binario(numero):
#     entero, decimal = str(numero).split(".")    
#     entero = int(entero)
#     decimal = f"{0}.{decimal}"
#     decimal = float(decimal)
#     residuos = []

#     while entero > 0:
#         residuo = entero % 2
#         residuos.append(str(residuo))
#         entero = entero // 2

#     while decimal > 1.0:
#         decimal = decimal * 2
#         # residuos.append(str(residuo))
#         print(decimal)
    
#     residuos.reverse()
#     binario = ''.join(residuos)
    
#     print(binario)

# numero = 6.5
# calcular_binario(numero)

# nombre_archivo = "crisss_35.txt"

# with open(nombre_archivo, "w") as archivo:
#     archivo.write("Cristhoper Vargas\n")
#     archivo.write("25\n")
#     archivo.write("PHP")

# with open(nombre_archivo, "r") as file:
#     print(file.read())

# os.remove(nombre_archivo)

tienda = "tienda_cris.txt"

open(tienda, "a")

while True:


    print("Bienvenido a la tienda de cris")
    print("Selecciona una opcion para comenzar")
    print("1. Añadir producto")
    print("2. Consultar producto")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Listar productos")
    print("6. Calcular venta total")
    print("7. Calcular venta por producto")
    print("8. Salir")

    opcion = int(input("Selecciona una opcion: "))

    match opcion:

        case 1:
            print("--- Añadir producto ---")
            producto = str(input("Ingresa el nombre del producto: "))
            cantidad = int(input("Ingresa las unidades: "))
            precio = int(input("Ingresa el precio: "))
            
            with open(tienda, "a") as archivo:
                archivo.write(f"{producto} - {cantidad} unidad(es) - Precio: {precio}\n")

        case 2:
            print("--- Consultar producto ---")
            producto = str(input("Ingresa el producto que deseas consultar: "))
            with open(tienda, "r") as archivo:
                for resultado in archivo.readlines():
                    if resultado.split(" - ")[0] == producto:
                        print(resultado)
                        break
        
        case 3:
            print("--- Actualizar producto ---")
           
            with open(tienda, "r") as archivo:
                resultados = archivo.readlines()

            if len(resultados) == 0:
                print("** La lista esta vacia **")
            else:
                producto = str(input("Ingresa el producto a actualizar: "))     
                cantidad = int(input("Ingresa las unidades: "))
                precio = int(input("Ingresa el precio: ")) 
                with open(tienda, "w") as archivo:
                    for resultado in resultados:
                        if resultado.split(" - ")[0] == producto:
                            archivo.write(f"{producto} - {cantidad} unidad(es) - Precio: {precio}\n")
                        else:
                            archivo.write(resultado)
        case 4:
            print("--- Eliminar producto ---")
            producto = str(input("Ingresa el producto a eliminar: "))
            with open(tienda, "r") as archivo:
                resultados = archivo.readlines()

            with open(tienda, "w") as archivo:
                for resultado in resultados:
                    if resultado.split(" - ")[0] != producto:
                        archivo.write(resultado)
        
        case 5:
            print("--- Lista de productos ---\n")
            with open(tienda, "r") as archivo:
                print(archivo.read())

        case 6:
            with open(tienda, "r") as archivo:
                resultados = archivo.readlines()

            if len(resultados) == 0:
                print("** La lista esta vacia **")
            else:
                total = 0
                for resultado in resultados:
                    cantidad = resultado.split(" - ")[1]
                    cantidad = cantidad.replace(" unidad(es)", "")
                    precios = resultado.split(" - ")[2]
                    precios = precios.replace("Precio: ", "")
                    total += int(precios) * int(cantidad)

                print(f"\nVenta total: ${total}\n")

        case 7:
            with open(tienda, "r") as archivo:
                resultados = archivo.readlines()

            if len(resultados) == 0:
                print("** La lista esta vacia **")
            else:
                producto = str(input("Ingresa el producto: "))
                
                total = 0
                for resultado in resultados:
                    
                    nombre_producto = resultado.split(" - ")
                    if producto == nombre_producto[0]:
                        cantidad = nombre_producto[1]
                        cantidad = cantidad.replace(" unidad(es)", "")
                        precios = nombre_producto[2]
                        precios = precios.replace("Precio: ", "")
                        total += int(precios) * int(cantidad)
                        break
                
                print(f"\nVenta total: ${total}\n")


        case 8:
            os.remove(tienda)
            exit()