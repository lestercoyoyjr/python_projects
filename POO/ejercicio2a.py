class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def imprimir(self):
        print(f'\nEl nombre es: {self.nombre}\nY la edad es: {self.edad}')

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre,edad)
        self.grado = grado

    def imprimirGrado(self):
        print(f'''\nEl nombre es: {self.nombre}
              \nLa edad es: {self.edad}
              \nEl grado es: {self.grado}o  ''')


persona1 = Persona("Luis", 15)
estudiante1 = Estudiante("Carlos",14,7)

persona1.imprimir()
estudiante1.imprimirGrado()
