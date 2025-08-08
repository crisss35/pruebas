
class Animal :
    def __init__(self, especie, edad):
        self.especie = especie
        self.edad = edad
    def describeme(self):
        print("Soy un", type(self).__name__)

class Perro(Animal):
    def __init__(self, especie, edad, dueño):
        super().__init__(especie, edad)
        self.dueño = dueño


perro = Perro("Mamifero", 5, "Cris")

print(perro)
