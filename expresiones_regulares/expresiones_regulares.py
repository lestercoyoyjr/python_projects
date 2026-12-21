# regex
import re

texto = '''Hola meastro, esta es la cadena 1. como estas mi capitan
Esta es la linea 2 de texto.
Y esta es la final (linea 3) definitiva mi capitan 225
abab abab'''

resultado1 = re.search("Hola", texto)   # el primer 'hola'
resultado2 = re.findall("esta", texto, flags=re.IGNORECASE)   # todos los 'esta'

# minuscula Y MAYUSCULA son lo opuesto
# EJEMPLO
# '\d' Busca digitos numericos del 0 - 9
resultado3 = re.findall(r'\d',texto)
# '\D' Busca TODOS LOS NO digitos numericos del 0 - 9
resultado4 = re.findall(r'\D',texto)

# '\w' Busca caracteres alfanumericos [a-z A-Z 0-9 _]
resultado5 = re.findall(r'\w',texto)

# '\s' Busca espacios en blanco -> espacios, tabs, saltos de linea
resultado6 = re.findall(r'\s',texto)

# '.' Busca TODOD MENOS saltos de linea ('\n' para buscar los saltos)
resultado7 = re.findall(r'.',texto)

# '\' cancelar caracteres especiales (Adelante de cualquiera de los anteriores)
resultado8 = re.findall(r'\.',texto)

# Buscar un numero, luego un punto y un espacio
resultado9 = re.findall(r'\d\.\s',texto)

# Buscar el comienzo de una linea. Si una palabra se encuentra al inicio
resultado10 = re.findall(f'^Esta',texto, flags=re.M) # en cada linea, multilinea con flags

# Buscar el final
resultado11 = re.findall(f'capitan$',texto, flags=re.M)

# Buscar "{n}" cantidad de veces el valor de la izquierda
resultado12 = re.findall(r'\d{3}',texto) # encuentra 3 numeros juntos

# rangos {n,m} minimo y maximo de coincidencias
resultado13 = re.findall(r'\d{1,4}',texto) # minimo 1 digito, maximo 4

# conjuntos o grupos
resultado14 = re.findall(r'(ab){2,4}',texto) # texto 'ab' min 2, max 4
                                             # [] todas las coincidencias
                                             # () si encuentra 2,4 solo devuelve ese numero

print("\n",resultado1)
print("\n",resultado2)
print("\n",resultado3)
print("\n",resultado4)
print("\n",resultado5)
print("\n",resultado6)
print("\n",resultado7)
print("\n",resultado8)
print("\n",resultado9)
print("\n",resultado10)
print("\n",resultado11)
print("\n",resultado12)
print("\n",resultado13)
print("\n",resultado14)