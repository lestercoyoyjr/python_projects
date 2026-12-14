# crear una funcion lambda

multiplicar_por_dos =  lambda x : x*2

print(multiplicar_por_dos(5))

numeros = [1,2,3,4,5,6,7,8,9]

# funcion par o impar
def es_par(num):
    if(num%2==0):
        return True

numeros_pares1 = filter(es_par, numeros)
print("\nSin lambda: ", list(numeros_pares1))

# creando lo anterior con lambda
numeros_pares2 = filter(lambda numero:numero%2==0, numeros)
print("\nCon lambda: ", list(numeros_pares2))