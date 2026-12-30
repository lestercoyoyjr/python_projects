# Agregar codigo antes o despues de una funcion
def decorador(funcion):
    # agrega codigo a una funcion preestablecida
    def funcion_modificada():
        print("\nAntes de llamar a la funcion")
        funcion()
        print("\nDespues de llamar a la funcion")
    return funcion_modificada

def saludo():
    print("\nHola Dalto")

# # variable que es igual a una funcion
# saludo_modificado = decorador(saludo)

# # ahora la variable se vuelve funcion
# saludo_modificado()

# Version optima. Hace lo mismo que el anterior
@decorador
def saludo():
    print("Hola como estas?")

saludo()