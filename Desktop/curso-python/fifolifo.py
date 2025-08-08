
#* Pilas
# stack = []

# stack.append(1)
# stack.append(2)
# stack.append(3)

# ultimo_item = stack[len(stack) - 1] #* El ultimo elemento del arreglo
# # print(stack)
# # print(ultimo_item)
# # del stack[len(stack) - 1] #* Borrar el ultimo elemento que se ingreso - LIFO, similar a un .pop
# # print(stack)

# #* Colas
# queue = []

# queue.append(1)
# queue.append(2)
# queue.append(3)

# print(queue)
# del queue[0] #* FIFO
# print(queue)


def navegar():
    stack = []
    while True:

        opcion = input("Ingresa una url o selecciona una accion (atras/adelante): ").lower()

        if opcion == "atras":
            if len(stack) > 0: #* Si hay una url se borra simulando volver hacia atras
                stack.pop()     
        elif opcion == "adelante":
            pass
        else:
            stack.append(opcion)

        
        if len(stack) > 0:
            print(f"Has navegado a la web: {stack[len(stack) - 1]}.")
        else:
            print("Estas en la pagina de inicio")


# navegar()

def documentos():
    queue = []

    while True:

        opcion = input("Sube un documento o selecciona imprimir/salir: ")

        if opcion == "imprimir":
            if len(queue) > 0:
                print(f"Imprimiendo: {queue.pop(0)}")
        elif opcion == "salir":
            print("Saliendo del sistema")
            exit()
        else:
            queue.append(opcion)

        print(f"Cola de impresión: {queue}")

documentos()