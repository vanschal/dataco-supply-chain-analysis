import pandas as pd
import sqlite3

#SETTING UP THE INITIAL DATABASE FOR ANALYSIS

df = pd.read_csv('DataCoSupplyChainDataset.csv', encoding='latin-1')
conn = sqlite3.connect('supply_chain.db')
df.to_sql('orders', conn, index=False, if_exists='replace')
test = pd.read_sql('SELECT COUNT(*) as total_rows FROM orders', conn)
print(f"Loaded {test['total_rows'][0]} rows")

conn.close()