# class Animal:
#     def __init__(self,nombreAnimal):
#         self.nombre = nombreAnimal

#     def comer(self):
#         print(f'\nEl animal {self.nombre} va a comer')

# class Mamifero(Animal):
#     def __init__(self,nombreAnimal, mamiferoTrue, volarTrue):
#         super().__init__(nombreAnimal, volarTrue)
#         self.mamiferoTrue = mamiferoTrue

#     def amamantar(self):
#         return f'\nPuede Amamantar? {self.mamiferoTrue}'

# class Ave(Animal):
#     def __init__(self,nombreAnimal, volarTrue):
#         super().__init__(nombreAnimal)
#         self.volarTrue = volarTrue
    
#     def volar(self):
#         return f'\nPuede Volar? {self.volarTrue}'

# class Murcielago(Mamifero,Ave):
#     def __init__(self,nombreAnimal, mamiferoTrue, volarTrue):
#         super().__init__(nombreAnimal, mamiferoTrue, volarTrue)

# murcielago1 = Murcielago("Murcielago", True, True)

# amamantar = murcielago1.amamantar()
# volar = murcielago1.volar()

# murcielago1.comer()
# print(f'\n{amamantar} {volar}')
# print(f'\n{Murcielago.mro()}')


# Puede ser mas facil
class Animal:
    def comer(self):
        print("\nEl animal esta comiendo")

class Ave:
    def volar(self):
        print("\nEl animal esta volando")

class Mamifero(Animal):
    def amamantar(self):
        print("\nEl animal esta amamantando")

class Murcielago(Mamifero,Ave):
    pass

murcielago = Murcielago()

murcielago.comer()
murcielago.amamantar()
murcielago.volar()
print(f'\n{Murcielago.mro()}')