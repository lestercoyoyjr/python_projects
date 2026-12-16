# from funciones.crear_funciones import saludar2 # import from routing. No funciona si no agregamos el resto de modulos sys y path
import sys  # para importar modulos en otras carpetas

sys.path.append("/Users/lestercch/dev/python_projects/funciones")
import crear_funciones  # tira error pero es advertencia en realidad

print("\n", sys.builtin_module_names) # todos los metodos con los que podemos trabajar
print("\n", sys.path) # conocer donde se encuentran esos modulos


print(crear_funciones.saludar2("Lucas", "hombre"))