class MiClase:
    def __init__(self):
        self._atributo_privado = 'valor1'       # '_' para atributo privado
        self.__atributo_muy_privado = "valor2"  # '__' para mas privacidad

    def _hablar(self):                          # Lo ejecuta pero es metodo privado
        print("Hablar")
    
    def __hablar(self):                         # No lo ejecuta porque es metodo privado
        print("Hablar")

objeto = MiClase()
print(objeto._atributo_privado)     # lo imprime pero indica que es privado
# print(objeto.__atributo_privado)  # aqui ya no se accede igual y genera error