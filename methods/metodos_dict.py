# metodos de diccionarios

# keys() -> devuelve las claves del diccionario1
# get() -> devuelve el valor de una clave especifica
# clear() -> elimina todos los elementos del diccionario1
# pop() -> elimina un elemento
# items() -> para iterar el dict

diccionario1 = {
    "nombre": "Juan",
    "apellido": "Perez",
    "subs": 10000000
}

diccionario2 = {
    "nombre": "Juan",
    "apellido": "Perez",
    "subs": 10000000
}

# claves del diccionario1
claves = diccionario1.keys() # tambien nos sirve para iterar el diccionario1
print("\n",claves)

# devolver el valor de una clave especifica
valor = diccionario1.get("nombre")

# una clave especifica
valor = diccionario1["nombre"] # es mejor usar get porque si la clave no existe, no nos devuelve un error, sino None
print("\n",valor)

# eliminar un elemento del diccionario1
diccionario2.pop("subs")
print("\n",diccionario2)

# eliminar multiples elementos del diccionario2
diccionario2.pop("nombre", "apellido")
print("\n",diccionario2)

# items para iterar el diccionario1
diccionario_iterable = diccionario1.items()
print("\n", diccionario_iterable)

# eliminar todos los elementos
diccionario2.clear()
print("\n", diccionario2)