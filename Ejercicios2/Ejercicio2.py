# armar la clase

# peidr el nombre y la edad de los companeros que vinieron hoy a la clase

def obtener_companeros(cantidad_companeros):
    companeros = []
    for i in range(cantidad_companeros):
        nombre = input("\nIngrese el nombre del companero: ")
        edad = int(input("\nIngrese la edad del companero: "))
        companero = (nombre,edad)
        companeros.append(companero)
    companeros.sort(key=lambda x:x[1])  # Ordena del mayor al menor en edad
    asistente = companeros[0][0]    # Devuelve una tupla con (nombre,edad) y accedemos al nombre, y definimos asistente y profesor

    # desempaquetado
    profesor = companeros[-1][0]    # ultimo elemento es siempre -1
    return asistente,profesor

asistente, profesor = obtener_companeros(5)
print(f"\nEl profesor es: {profesor} y el asistente es: {asistente}")