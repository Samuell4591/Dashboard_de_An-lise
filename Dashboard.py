import sqlite3
import pandas as pd  
import matplotlib.pyplot as plt  


conn = sqlite3.connect("controle_financeiro.db")

df = pd.read_sql_query("SELECT * FROM transacoes", conn)


print(df.describe())

df.groupby('descricao')['valor'].sum().plot(kind='bar')
plt.title("Valores por descrição")
plt.ylabel("Valor")
plt.show()

conn.close()
