# Leer archivo csv @tabla_prb.csv y mostrar el promedio de los valores de la columna "Valor_A" y "Valor_B".
import pandas as pd

df = pd.read_csv("tabla_prb.csv", sep="|")
print(df.head())

# Muestra las estadísticas de forma clara y legible.
print("Estadísticas de la columna Valor_A:")
print(f"Media: {df['Valor_A'].mean()}")
print(f"Mediana: {df['Valor_A'].median()}")
print(f"Desviación estándar: {df['Valor_A'].std()}")
print("Estadísticas de la columna Valor_B:")
print(f"Media: {df['Valor_B'].mean()}")
print(f"Mediana: {df['Valor_B'].median()}")
print(f"Desviación estándar: {df['Valor_B'].std()}")

# Genera una gráfica de dispersión de una columna vs. la otra
import matplotlib.pyplot as plt
plt.scatter(df['Valor_A'], df['Valor_B'])
plt.xlabel('Valor_A')
plt.ylabel('Valor_B')
plt.title('Gráfica de dispersión de Valor_A vs. Valor_B')
plt.show()
