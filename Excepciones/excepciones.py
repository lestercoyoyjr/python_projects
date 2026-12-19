def sumar_dos():
    
    while True:
        a = input("Numero 1: ")
        b = input("Numero 2: ")
        try:
            resultado = int(a)+int(b)
            break
        # except Exception as e:
        #     print("\nTer pedi un numero salame! No te hagas el gracioso")
        #     print(f"ERROR! {e}")                # muestra el error y el valor
        #                                         # con "Exception" como 
        #     print(f"ERROR! {type(e).__name__}")
        # lo usaremos abajo como buena practica de excepcion
        except ValueError as e:
            print("\nTer pedi un numero salame! No te hagas el gracioso")
            print(f"ERROR! {e}")
        else:
            break
        # se ejecuta no importa que opcion tome
        finally:
            print("\nManejo de excepcion finalizado")
    return resultado

print(sumar_dos())