
usuarios = [["Cristhoper", 7], ["Nicolas", 1], ["Alejandro", 5]]

# nombres = []

# for usuario in usuarios:
#     nombres.append(usuario[0])
# print(nombres)

#* El mismo resultado de arriba
#* Aqui hay un for que itera y el primer elemento es como deseo transformar los items
# nombres = [usuario[0] for usuario in usuarios] #* Esto es una transformacion (map)

#* Esto es similar pero se añade un if, esto es una filtracion (filter)
# nombres = [usuario for usuario in usuarios if usuario[1] > 2]

#* Filtrar y transformar
# nombres = [usuario[0] for usuario in usuarios if usuario[1] > 2]

# nombres = list(map(lambda usuario: usuario[0], usuarios)) #* Usando lambda

menos_usuarios = list(filter(lambda usuario: usuario[1] > 2, usuarios))
print(menos_usuarios)