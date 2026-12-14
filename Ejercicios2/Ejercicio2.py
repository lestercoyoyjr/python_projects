# ARMAR LA CLASE

# peidr el nombre y la edad de los companeros que vinieron hoy a la clase
def obtener_companeros(cantidad_companeros):
    companeros = []
    for i in range(cantidad_companeros):
        nombre = input("\nIngrese el nombre del companero: ")
        edad = int(input("\nIngrese la edad del companero: "))
        companero = (nombre,edad)
        companeros.append(companero)
    companeros.sort(key=lambda x:x[1])  # Ordena del mayor al menor en edad
    asistente = companeros[0][0]    # Devuelve una tupla con (nombre,edad) 
                                    # y accedemos al nombre, y definimos asistente y profesor

    # desempaquetado
    profesor = companeros[-1][0]    # ultimo elemento es siempre -1
    return asistente,profesor

asistente, profesor = obtener_companeros(5)
print(f"\nEl profesor es: {profesor} y el asistente es: {asistente}")



# NUMEROS PRIMOS HASTA EL NUMERO QUE LE DAMOS

# Encuentra si es primo
def numeros_primos(num):
    for i in range (2, num-1):
        if num%i==0:
            return False
    return True

# crea una lista con todos los primos
def primos_hasta(num):
    primos = []
    for i in range(2,num+1):
        resultado = numeros_primos(i)
        if resultado == True: primos.append(i)
    return primos

resultado = primos_hasta(13)
print(f"\nEl resultado es {resultado}")


# SERIE DE FIBONNACCI
def fibonnacci (num):
    fibonnacci_lista = []
    a,b = 0,1
    for i in range(num+1):
        if b > num: return fibonnacci_lista
        # desempaquetamos
        else: 
            fibonnacci_lista.append(b)
            a, b = b, a+b

resultado = fibonnacci(20)
print(f"\nResultado {resultado}")