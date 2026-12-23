class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado

    def estudiar(self):
        print(f"\nEl estudiante {self.nombre}, con {self.edad} anyos de edad, esta estudiando en el grado {self.grado}")


nombre = input("\nIngrese el nombre del estudiante: ")
edad = input("\nIngrese la edad del estudiante: ")
grado = input("\nIngrese el grado del estudiante: ")


estudiante1 = Estudiante(nombre.capitalize(), edad, grado)
estudiante1.estudiar()