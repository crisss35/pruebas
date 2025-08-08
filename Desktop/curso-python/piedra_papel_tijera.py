
import random

opciones = ["piedra", "papel", "tijeras"]

while True:
    jugador = input("Piedra, papel o tijeras?: ").lower()
    if jugador in opciones:
        break

oponente = random.choice(opciones)
print(f"El oponente eligio {oponente}")

if jugador == oponente:
    print("Hay un empate")
elif jugador == "piedra" and oponente == "papel":
    print("Perdiste")
elif jugador == "papel" and oponente == "tijeras":
    print("Perdiste")
elif jugador == "tijeras" and oponente == "piedra":
    print("Perdiste")
elif jugador == "piedra" and oponente == "tijeras":
    print("Ganaste!!")
elif jugador == "papel" and oponente == "piedra":
    print("Ganaste!!")
elif jugador == "tijeras" and oponente == "papel":
    print("Ganaste!!")

