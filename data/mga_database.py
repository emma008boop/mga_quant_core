import os 
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_PATH = os.path.join(BASE_DIR, 'MGA_Master_Leads_Large.xlsx')
DB_PATH = os.path.join(BASE_DIR, 'mga_quant.db')

def import_excel_to_sqlite():
    df = pd.read_excel(EXCEL_PATH, engine='openpyxl')
    
    conn = sqlite3.connect(DB_PATH)
    
    df.to_sql('accounts', conn, if_exists='replace', index=False)
    conn.close()
    
if __name__ == "__main__":
    import_excel_to_sqlite()    