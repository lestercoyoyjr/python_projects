import pandas as pd
df = pd.read_csv("ejemplo.csv")

print("\n",df)

# cambiar tipo de dato de int a string
df['edad'] = df['edad'].astype(str)
print("\n",df['edad'],"\n")

# mostrar tipo de dato
print(type(df['edad'][0]))  # str por el astype

# reemplazar
df['nombre'].replace('lucas','Maestro', inplace=True)
print("\n",df['nombre'])

# datos que faltan en el csv
print("\n",df)          # antes
df = df.dropna()
print("\n",df)          # despues

# datos que se repiten
df = df.drop_duplicates()
print("\n",df)

# crear nuevo csv
df.to_csv("datos_limpios.csv")
print("\n",df)