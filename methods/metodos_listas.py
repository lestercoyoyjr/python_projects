# metodos de listas
lista1 = list("Hola maquinola soy Dalto")
lista2 = list(["Hola", "maquinola", "soy", "Dalto"])
lista3 = list(range(1, 10))
print("\n",lista1) # es una lista de caracteres
print("\n",lista2) # es una lista de strings


resultado = len(lista1) # longitud de la lista por caracteres
print("\n",resultado)
resultado = len(lista2) # longitud de la lista por strings
print("\n",resultado)


# agreagar elementos a la lista
agregar_elemento = lista1.append("JAJAJAJAJA")
print("\n",lista1)

# agregar elementos a la lista en una posicion especifica
lista1.insert(0, "JAJAJAJAJA")
print("\n",lista1)

# agregar varios elementos a la lista
lista1.extend(["JAJAJAJAJA", "JAJAJAJAJA", "JAJAJAJAJA"]) # tenemos que agregar una lista
print("\n",lista1)

# eliminar elementos de la lista
lista1.remove("JAJAJAJAJA")
print("\n",lista1) # elimina el primer elemento que encuentre

# eliminar el ultimo elemento de la lista
lista1.pop()
print("\n",lista1)

# eliminar un elemento de la lista por su valor
lista1.remove("JAJAJAJAJA")
print("\n",lista1)

# ordernar la lista
lista3.sort()
print("\n",lista3) # ordena la lista en forma ascendente. Solo funciona con numeros y booleanos.

# ordernar la lista de forma descendente
lista3.sort(reverse=True)
print("\n",lista3)

# invertir la lista
lista2.reverse()
print("\n",lista2) # invierte la lista, no ordena.


# verificando si un elemento se encuentra en la lista
elemento_encontrado = lista2.index("Hola")
print("\n Elemento encontrado en la posicion: ",elemento_encontrado) # 3 porque antes se invirtio la lista.



# eliminar todos los elementos de la lista
# Siempre dejarlo al final de cualquier procedimiento que hagamos con la lista
lista1.clear()
print("\n",lista1)