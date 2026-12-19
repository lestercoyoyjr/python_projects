import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("pedos.csv")
print(df)

# primer grafico
sns.lineplot(x="fecha",y="pedos", data=df)

# identificar el punto mas alto del grafico
plt.plot("01-09",17,"o")

# mostrar grafico
plt.show()