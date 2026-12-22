# class separado_por_guiones_bajos    # Snake case
# class primerLetraMayusculaRestoMinuscula   # Camel case
# class PrimerDeTodoMayuscula         # Pascal case (Recomendacion)

class Celular:
    # metodo constructor, lo primero que se ejecuta
    def __init__(self, marca, modelo, camara):
        self.marca = marca          # "self" es como decir "Celular.marca"
        self.modelo = modelo
        self.camara = camara
    #marca = ""                     # propiedad/atributo

    def llamar(self):
        print(f"\nEstas llamando desde un {self.modelo}")
    
    def cortar(self):
        print(f"\nEstas cortando desde un {self.modelo}")

# celular1 = Celular()    # objeto/instancia
celular1 = Celular("Samsung", "S23","48MP")
celular2 = Celular("Apple", "Iphone","12MP")

print("\n", celular1)
print("\n", celular2.modelo)

celular1.llamar()
celular2.cortar()