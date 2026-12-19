import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("bigotes.csv")
print(df,"\n")

# primer grafico
sns.boxplot(x="categoria",y="valor", data=df)

# mostrar grafico
plt.show()