import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cofla_ingresos.csv")
print(df,"\n")

# primer grafico
sns.barplot(x="fuente",y="ingresos", data=df)

# suma de ingresos
total_ingresos = df['ingresos'].sum()
print(f"El total de ingresos es de: ${total_ingresos} USD")

# mostrar grafico
plt.show()