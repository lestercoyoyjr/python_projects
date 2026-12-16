# permiso de escritura

# para append 'a'
with open("/Users/lestercch/dev/python_projects/Archivos/texto.txt", 'a', encoding="UTF-8") as archivo:


    # linea original para 'w'
    # with open("/Users/lestercch/dev/python_projects/Archivos/texto.txt", 'w', encoding="UTF-8") as archivo:

    # sobreescribir el archivo
    # archivo.write("jajajaja la concha de su madre")   # escribiendo una linea
    # archivo.writelines(["jajajaja la concha de su madre", "\nDandole duro!"]) # varias lineas

    # acumula, no sobreescribe
    # append
    archivo.write("jajajaja la concha de su madre") 
    archivo.write("jajajaja la concha de su madre") 
    archivo.write("jajajaja la concha de su madre") 
    archivo.write("jajajaja la concha de su madre") 
    archivo.write("jajajaja la concha de su madre") 
