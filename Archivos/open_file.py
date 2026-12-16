archivo = open("/Users/lestercch/dev/python_projects/Archivos/texto.txt") # solo no hace nada

# IMPORTANTE
# Comentamos cada linea de lectura utilizada ya que no podemos usarlas
# al mismo tiempo porque el archivo solo puede leerse una sola vez

# si apareciera un error de caracteres al leer, debemos agregar el `encoding="UTF-8"`
# para poder leerlo

# print("\n", archivo.read())

# leer linea especifica
# linea1 = archivo.readline(1) # la primera linea y/o el numero de caracteres especifico
# print("\n", linea1)

# leer lineas
lineas = archivo.readlines() # devuelve una lista
print("\n", lineas)


# para forzar a cerrar el archivo
archivo.close()