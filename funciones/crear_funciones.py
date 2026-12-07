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