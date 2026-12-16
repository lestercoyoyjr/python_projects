# como leer archivos de forma optima
# consume menos recursos y usa menos codigo

with open("/Users/lestercch/dev/python_projects/Archivos/texto.txt") as archivo:
    
    # leemos el archivo
    contenido = archivo.read()

    # mostramos el rachivo
    print("\n", contenido)

# no es necesario cerrarlo al usar with open 
