import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dispersion.csv")
print(df,"\n")

# primer grafico
sns.scatterplot(x="tiempo",y="dinero", data=df)

# mostrar grafico
plt.show()