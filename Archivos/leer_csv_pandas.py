import pandas as pd

print(type(pd))

# dataframe = "df"
# estructura de datos bidimensionales
df = pd.read_csv("/Users/lestercch/dev/python_projects/Archivos/ejemplo.csv")

print("\n",df)
print("\n",df["nombre"])

# actualizar datos
df = pd.read_csv("/Users/lestercch/dev/python_projects/Archivos/ejemplo.csv", names=["name","lastname","age"])

print("\n",df)

print("\n",df["name"])


# slicing (inicia desde posicion 1)
cadena = "0123456789"
print("\n",cadena[:])       # todos los elementos
print("\n",cadena[:7])      # desde posicion 1 hasta al elemento mencionado
print("\n",cadena[2:7])     # desde posicion 2 hasta 7


# sort by age (asc)
df_ordenado = df.sort_values("age")
print("\n",df_ordenado)

# sort by age (desc)
df_ordenado = df.sort_values("age", ascending=False)
print("\n",df_ordenado)

# concatenate 2 dataframes
df2 = pd.read_csv("/Users/lestercch/dev/python_projects/Archivos/ejemplo.csv")

df_concatenate = pd.concat([df,df2], axis=0)    # axis is to apped rows,
                                                # 0 horizontally
                                                # 1 vertically
print("\n",df_concatenate)

# accediendo a las primeras filas con head()
primeras_filas = df.head(3)   # numero de filas a mostrar
print("\n",primeras_filas)

# accediendo a las ultimas filas con tail()
ultimas_filas = df.tail(3)   # numero de filas a mostrar
print("\n",ultimas_filas)

# accediendo a la cantidad de filas y clumnas con shape
filas_y_columnas_totales = df.shape
print("\n",filas_y_columnas_totales)
filas, columnas = df.shape  # desempaquetado

# obteniendo estadisticas
df_info = df.describe()
print("\n",df_info)

# accediendo elemento especifico del df con loc
elemento_especifico_loc = df.loc[2,"age"]
print("\n",elemento_especifico_loc)

# accediendo index del df con iloc
elemento_especifico_loc = df.iloc[2,2]  # mismo valor anterior con indeces
print("\n",elemento_especifico_loc)

# todas las filas de una columna con loc
apellidos = df.loc[:,"lastname"]
print("\n",apellidos)

# todas las filas de una columna con iloc
apellidos = df.iloc[:,1]
print("\n",apellidos)

# greater than 30
# mayor_30 = df.loc[df["age"]>30,:]
# print("\n",mayor_30)

# due to current schema, there has to be a conversion before
#mayores
df_filtrado = df[pd.to_numeric(df["age"], errors="coerce") > 30]
print(df_filtrado)

# menores
df_filtrado = df[pd.to_numeric(df["age"], errors="coerce") < 30]
print(df_filtrado)


