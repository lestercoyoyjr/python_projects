class Animal():
    def sonido(self):
        pass


class Gato(Animal):
    def sonido(self):
        return "Miau"

class Perro(Animal):
    def sonido(self):
        return "Guau"

# polimorfismo de funciones
def hacer_sonido(animal):
    print(animal.sonido())

# polimorfismo de elementos
def recorrer(elemento):
    for item in elemento:
        print(f"El elemento actual es: {item}")

gato = Gato()
perro = Perro()

# mismo mensaje, solo cambio el objeto
print(perro.sonido())
print(gato.sonido())

# con funciones
hacer_sonido(perro)

# con tipos de argumento diferentes
lista1 = [1,2,3,4]
lista2 = ["maquina", "carro", "rueda"]
lista3 = "maquina"

recorrer(lista1)
recorrer(lista2)
recorrer(lista3)

# Tipo real y tipo declarado
# cual es la clase que se usa y cual es la base
# Se usa la clase Gato pero en realidad se usa Animal
print(Gato.mro())
print(Perro.mro())
