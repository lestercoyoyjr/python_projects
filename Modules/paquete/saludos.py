# SOLO TIENE SALUDOS

# funcion simple
def saludar1():
    print("\nHola Lucas, mi maestro, Como andas?")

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


# Parametros por defecto

def frase (nombre, apellido,adjetivo = "tonto"): # parametros posicionales, orden a seguir, si no hay argumento, imprimira el valor por defecto
    return f'{nombre} {apellido}, sos muy {adjetivo}'