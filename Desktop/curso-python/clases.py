
class Persona:
    
    def __init__(self, nombre: str, apellido: str):
        self.nombre_completo = f"{nombre} {apellido}"

    def caminar(self):
        print(f"{self.nombre_completo} esta caminando")

    @property
    def nombre(self):
        return self.nombre_completo
    
    @nombre.setter
    def nombre(self, nuevo_nombre):
        if isinstance(nuevo_nombre, str):
            self.nombre_completo = nuevo_nombre
        else:
            raise ValueError("El campo esta vacio")

persona = Persona("Cristhoper", "Vargas")
print(persona.nombre)
persona.nombre = "Nicolas Carrasco"
print(persona.nombre)
# print(persona.nombre_completo)
# persona.caminar()
# persona.nombre = "Cristhoper Vargas"
# persona.edad = 30
# print(persona.listar_persona())


class Pila:

    lista_productos = []

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def agregar(self):
        Pila.lista_productos.append({"Producto": self.nombre, "Precio": self.precio})

    def listar(self):
        length = len(Pila.lista_productos)
        print(f"Total de elementos: {length}")
        return self.lista_productos

    def eliminar(self):
        length = len(Pila.lista_productos)
        Pila.lista_productos.pop(length - 1)

# pila = Pila("Audifonos", 20000)
# pila.agregar()
# listaProductos = pila.listar()
# print(listaProductos)

class Cola:

    def __init__(self):
        self.cola = []

    def agregar(self, *items):
        for item in items:
            if isinstance(item, dict):
                self.cola.append(item)
            else:
                print(f"Elemento inválido, se esperaba un diccionario: {item}")


    def listar(self):
        for item in self.cola:
            print(item)
    
    def count(self):
        return len(self.cola)

    def eliminar(self):
        if self.count() == 0:
            print("La lista esta vacia")
            return None
        return self.cola.pop(0)

# cola = Cola()
# cola.agregar({"Producto": "Audifonos", "Precio": 25000})
# cola.agregar({"Producto": "Monitor", "Precio": 150000})
# cola.listar()
# print(cola.count())
