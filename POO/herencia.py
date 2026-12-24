class Persona:
    def __init__(self,nombre,apellido,edad,nacionalidad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.nacionalidad = nacionalidad

    def hablar(self):
        print("Hola! Estoy hablando\n")

# Herencia simple
class Empleado(Persona):    # asi se hereda
    # pass                    # hereda sin agregar atributos/propiedades adicionales
    def __init__(self,nombre,apellido,edad,nacionalidad,trabajo,salario):
        super().__init__(nombre,apellido,edad, nacionalidad)     # asi se heredan propiedades
        self.trabajo = trabajo
        self.salario = salario

# otra clase que hereda
class Estudiante(Persona):    # asi se hereda
    # pass                    # hereda sin agregar atributos/propiedades adicionales
    def __init__(self,nombre,apellido,edad,nacionalidad,notas,grado):
        super().__init__(nombre,apellido,edad, nacionalidad)     # asi se heredan propiedades
        self.notas = notas
        self.grado = grado

# Como funciona?
roberto = Empleado("Roberto", "Gomez", 43, "Argentino", "Programador", 100000)

print(roberto.nacionalidad,"\n")
roberto.hablar()                # Tambien funciona aun cuando es otra clase
print(roberto.salario,"\n")     # con la herencia
