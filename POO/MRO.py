# Metodo de Resolucion de Orden
# El metodo que Python utiliza para buscar que metodos de las clases
# y atributos se ejecutan primero
# Cual es la prioridad

class A:
    def hablar(self):
        print("Hola desde A")

class B(A):
    def hablar(self):
        print("Hola desde B")           # Si borramos este, seria C

class C(A):
    def hablar(self):
        print("Hola desde C")           # Con todas las anteriores, queda solo A

class D(B,C):
    def hablar(self):
        # print("Hola desde D")         # con este metodo, seria siempre la clase que llama
        pass                            # Sin el metodo, seria B porque es el primero

# Cual es el orden de ejecucion?
d = D()
d.hablar()          # Cual de todos los hablar se ejecuta?

# Si tuvieramos varias clases Padres, ira por la primera rama que hereda y luego por la otra

# Para buscar la jerarquia de clases
print(D.mro())

# Para ejecutar la clase en la parte mas baja
A.hablar(d)     # Ejecutar un objeto de arriba en el objeto mas bajo