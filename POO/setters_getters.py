class Persona:
    def __init__(self,nombre,edad):
        self.__nombre = nombre
        self.__edad = edad

    # obtener el nombre privado
    # getter
    def get_nombre(self):
        return self.__nombre

    # ahora definir el atributo
    # setter
    def set_nombre(self, new_nombre):
        self.__nombre = new_nombre


dalto = Persona("Lucas",21)
# print(dalto._edad)                 # como acceder al atributo apropiadamente?

# recibirlo apropiadamente
nombre = dalto.get_nombre()
print(nombre)                       # forma correcta
dalto.set_nombre("Pepito")          # setter

nombre = dalto.get_nombre()         # hay que volverlo a obtener luego del setter
print(nombre)

# si se hace de esta forma
dalto.__nombre = "Nuevo"           # no modifica nada
nombre = dalto.get_nombre()        
print(nombre)