
import csv


csv_archivo = "./trabajadores.csv"

# archivo = open(csv, "r+") #* Leer y escribir

# print(archivo.read())
with open(csv_archivo, "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

open("./nuevocsv.csv", "a")

lista = []
with open("./nuevocsv.csv", "r+", encoding="utf-8") as nuevo:
    for linea in lineas[1:]:
        formato = linea.replace(";", "\n")
        lista = formato