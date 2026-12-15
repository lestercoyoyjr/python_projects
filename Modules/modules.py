# import modulo_saludar   # llamada primer forma

# import modulo_saludar as m_saludar # using alias

# from modulo_saludar import saludar  # solo una funcion

# from modulo_saludar import *  # check if the import is low, if so, proceed, if not, it will make the program hangs because the module is too big

from modulo_saludar import saludar as salut # puedo usar alias con las funciones tambien

saludo = salut("Lucas")
print(saludo)

print("\n", type(salut)) # module is a namespace. If using from import, it's a function

print("\n", dir(salut)) # propiedades y metodos del namespace

# _pycache_ it's a folder created to execute modules faster

print("\n", salut.__name__) # el nombre original de la funcion en el modulo 

