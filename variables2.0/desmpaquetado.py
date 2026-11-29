datos_en_tupla = ("lucas", "dalto", 1000000)
datos_en_lista = ["lucas", "dalto", 1000000]
datos_en_set = {"lucas", "dalto", 1000000}


# Desempaquetado
nombre,apellido, subscriptores = datos_en_tupla # asignar valores de tupla, list, dict a variables
print("\n", nombre)
print("\n", apellido)
print("\n", subscriptores)

# creacion de tuplas con tuple()
tupla1 = tuple(["dato1","dato2"])

# creacion simple
tupla1 = "dato1","dato2"
print("\n", tupla1)

# tupla unica
tupla2 = "dato",
print("\n", tupla2)

# conjunto
set1 = set(["dato1", "dato2"])
print("\n", set1)

# Conjunto acepta no hashes, no mutables
# tenemos que convertir la lista
conjunto1 = frozenset(["dato1", "dato2"])
conjunto2 = {conjunto1, "dato3"}
print("\n", conjunto2)


# Teoria de conjuntos
conjunto1 = {1,3,5,7}
conjunto2 = {1,3,7}
conjunto3 = {2.4,6}

# Es subconjunto
resultado = conjunto2.issubset(conjunto1)
print("\n",resultado)
resultado = conjunto2 <= conjunto1
print("\n", resultado)

# es un superconjunto
resultado = conjunto1.issuperset(conjunto2)
print("\n",resultado)
resultado = conjunto1 >= conjunto2
print("\n", resultado)


# verificar si hay un numero en comun, true si no hay, false si los hay
resultado = conjunto2.isdisjoint(conjunto1)
print("\n",resultado)
resultado = conjunto3.isdisjoint(conjunto1)
print("\n",resultado)