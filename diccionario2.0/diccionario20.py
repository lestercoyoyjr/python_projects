# Diferente creacion de diccionarios

diccionario = dict(nombre = "Lucas", apellido = "Dalto")
print("\n", diccionario)

# listas son mutables, por lo tanto no pueden ser claves
diccionario = {("Lucas", "Dalto"), "jajaja"}
print("\n", diccionario)

# crear diccionario sin valores
diccionario = dict.fromkeys(["nombre", "apellidos"], "no se")
print("\n", diccionario)
diccionario = dict.fromkeys("ABCDE")
print("\n", diccionario)