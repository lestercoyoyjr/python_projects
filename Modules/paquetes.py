# importacion de paquetes

# para que sea un paquete, debe tener el archivo "__init__.py" para que lo 
# detecte como tal

# podemos tener subpaquetes (paquetes dentro de paquetes)
# pero tienen que contar con el archivo "__init__.py" como regla

import paquete.saludos

print("\n", type(paquete.__path__))   # indica que es un paquete si no tira error

print("\n", paquete.__path__)   # nos tira la ruta del paquete

paquete.saludos.saludar1()