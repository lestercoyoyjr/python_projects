animales = ["pez", "gato", "perro", "loro", "cocodrilo"]
numeros1 = range(1,5)
numeros2 = range(1,100,6)

# mostrar datos iterables cadenas
for animal in animales:
    print(f"\n Ahora la variable animal es igual a: {animal}")

for numero in numeros1:
    print(f"\nEl numero duplicado es: {numero*2}")

# bucles anidados
# tienen que tener la misma cantidad de elementos
for numero,animal in zip(numeros1, animales):
    print(f"\nrecorriendo lista 1: {numero}")
    print(f"\nrecorriendo lista 2: {animal}")

# iterar con range
print("\ncon un limite desde cero hasta limite-1:")
for num in range(10):
    print("\n", num)
print("\ncon rango de numeros:")
for num in range(5,10):
    print("\n", num)

# recorrer una lista
# no optima
print("\nrecorriendo una lista:")
for num in range(len(numeros2)): # recorriendo una lista
    print("\n", numeros2[num])
# optima
for num in enumerate(numeros1):
    print(num)  # devuelve una tupla
    indice = (num[0]) # indice 0
    valor = (num[1]) # indice 1
    print(f"\nEl indice es: {indice} y el valor es: {valor}")

# for/else
for numero in numeros2:
    print(f"\nEjecutando el ultimo bucle, valor actual: {numero}")
else:
    print(f"\n",numero)

# tuplas (Functiona igual que las listas)
animales = ("pez", "gato", "perro", "loro", "cocodrilo")
numeros1 = tuple(range(1,5))
numeros2 = tuple(range(1,100,6))

for numero in numeros2:
    print(f"\nEjecutando el ultimo bucle, valor actual: {numero}")
else:
    print(f"\n",numero)


# set/conjuntos
animales = {"pez", "gato", "perro", "loro", "cocodrilo"}
numeros1 = set(range(1,5))
numeros2 = set(range(1,100,6))

# forma correcta con conjuntos
for num in enumerate(numeros1):
    indice = (num[0]) # indice 0
    valor = (num[1]) # indice 1
    print(f"\nEl indice es: {indice} y el valor es: {valor}")


# diccionarios
diccionario = {
    "nombre": "Lucas",
    "apellido": "Dalto",
    "subs": 10000000
}

for datos in diccionario.items():
    key = datos[0]
    valor = datos[1]
    print(f"\nLa clave es {key} y el valor es {valor}")

# una linea de codigo para for
numeros1 = [x*2 for x in numeros1] # duplicar numeros
print("\n",numeros1)