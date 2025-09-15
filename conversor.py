import pandas as pd
import sqlite3

df = pd.read_csv(
    'MFPT_Abril_Junio_2024.CSV',
    low_memory=False,
    na_values=[0, '0']
)
print(df.info())

conn = sqlite3.connect("mfpt.db")
df.to_sql("mfpt", conn, if_exists="replace", index=False)
conn.close()
