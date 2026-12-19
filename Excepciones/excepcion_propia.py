# Creando la excepcion
class MiExcepcion(Exception):
    def __init__(self,err):
        print(f"\nERROR! Impresionante, comtetiste el siguiente error: {err}")

# Lanzamos excepciones y las manejamos
try: 
    raise MiExcepcion("\nJAJAJA! Persona no culta")
except:
    print("\nComo cometes ese error?")