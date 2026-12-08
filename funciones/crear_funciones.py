# funcion simple
def saludar1():
    print("\nHola Lucas, mi maestro, Como andas?")

saludar1()

# function con parametro
def saludar2(nombre, sexo):
    sexo = sexo.lower()
    if (sexo == "mujer"):
        adjetivo = "reina"
    elif (sexo == "hombre"):
        adjetivo = "titan"
    else:
        adjetivo = "amor"
    print(f'\nHola {nombre}, mi {adjetivo}, Como andas?')

saludar2("Camila", "Mujer")
saludar2("Dalto", "HOMBRE")
saludar2("Fran", "Binario")


# function con retorno de valores
def crear_password_random(num):
    chars = "fiopudsymnasdfaqaf"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 5
    password = f"{chars[c1]}{chars[c2]}{chars[c3]}{num_entero*2}"
    # print("\n", password)
    return password # no muestra en consola

passwordFuera = crear_password_random(1)
frase = f'Tu password nueva es: {passwordFuera}'
print("\n", frase)

# Con argumentos. Forma no optima
def suma1(a,b):
    return a+b

resultado1 = suma1(10,15)
print("\n", resultado1)

# otra forma no optima
def suma2(lista):
    numeros_sumados = 0
    for numero in lista:
        numeros_sumados = numeros_sumados + numero
    return numeros_sumados

resultado2 = suma2([3,4,6,10,20,3])
print("\n", resultado2)

# FORMAS OPTIMAS PARA SUMAR

# forma optima: usando "args"
# tienen que ser usado al final de los argumentos siempre
def suma3(nombre, *numeros):  # hace que todos los parametros sean uno
    return f'\n para ti {nombre}, la suma total es: {sum(numeros)}'
    
resultado3 = suma3("dalto", 3,4,6,10,20,3)
print("\n", resultado3)


# otra forma optima, mismo resultado
def suma4(numeros):  
    # print(*numeros) # para mostrar el listado de numeros
    return sum(*[numeros]) # el args va en el retorno
    
resultado4 = suma4([3,4,6,10,20,3])
print("\n", resultado4)


# Parametros por defecto

def frase (nombre, apellido,adjetivo = "tonto"): # parametros posicionales, orden a seguir, si no hay argumento, imprimira el valor por defecto
    return f'{nombre} {apellido}, sos muy {adjetivo}'

# keyword arguments
frase_resultante = frase(adjetivo="capo", nombre="Lucas", apellido="Dalto") # parametros de palabra, orden no afecta
print("\n", frase_resultante)