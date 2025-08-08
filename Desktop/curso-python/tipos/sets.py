
#* Set significa grupo o conjunto, no permite duplicados

primer = {1, 1, 2, 2, 3, 4} #* Set

segundo = [3, 4, 5]
segundo = set(segundo) #* Crear set en base a una lista
# print(primer | segundo) #* Union de sets

# print(primer & segundo) #* Interseccion: Devuelve los items que esten en ambos sets
#* Diferencia: Mantiene los items que esten solo en el primer set 
#* Si alguno esta en el segundo se omite
# print(primer - segundo)

#* Diferencia simetrica: Devuelve los items que esten en el primer y segundo set 
#* Si hay items repetidos en ambos, estos se omiten
print(primer ^ segundo)