numeros = [4,7,1,42,15]

# numero mayor de una lista
numero_mas_alto = max(numeros)
print("\n", numero_mas_alto)

# numero menor de una lista
numero_mas_bajo = min(numeros)
print("\n", numero_mas_bajo)

# redondear el numero
numero = round(12.876327864,6) # agregar decimales con la coma
print("\n", numero)

# resultado bool
resultado_bool = bool(None) # vacio o none -> falso
print("\n", resultado_bool)
resultado_bool = bool (-1) # cualquier valor distinto a cero -> true
print("\n", resultado_bool)

# all retorna bool pero para iterables
resultado_all = all([234, "true", "Hola"])
print("\n", resultado_all)              # True
resultado_all = all([234, None, "Hola"])
print("\n", resultado_all)              # False

# suma total
suma_total = sum(numeros) # solo numeros
print("\n", suma_total)
