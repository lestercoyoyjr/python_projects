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

class Artista:
    def __init__(self,habilidad):
        self.habilidad = habilidad

    def mostrar_habilidad(self):
        print(f"\nMi habilidad es: {self.habilidad}")

class EmpleadoArtista(Persona, Artista):    # Hereda de ambos
    def __init__(self, nombre,apellido,edad,nacionalidad, habilidad, salario, empresa):
        # En lugar de "super()" usamos el nombre de ambas clases
        Persona.__init__(self, nombre, apellido, edad, nacionalidad)
        Artista.__init__(self, habilidad)
        self.salario = salario
        self.empresa = empresa

    def mostrar_habilidad(self):
        print("no tengo jajaja")

    def presentarse(self):
        # return f'\n{super().mostrar_habilidad()}'     # Invoca la clase padre
        print (f'\nHola soy {self.nombre}, tengo la habilidad de {self.habilidad} y trabajo en {self.empresa}')        # Invoca la clase actual


# Como funciona?
roberto = EmpleadoArtista("Roberto", "Gomez", 43, "Argentino", "Cantar", 100000, "Programador")

roberto.presentarse()

# saber si es una herencia
herencia = issubclass(EmpleadoArtista,Artista)      # True
print("\n", herencia)
herencia = issubclass(Artista,Artista)              # False
print("\n", herencia)

# instancia
instancia = isinstance(roberto, EmpleadoArtista)    # True, creado de esa clase
