import os 
import sqlite3
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "mga_quant.db")

@app.get("/api/v1/accounts")
def get_accounts(search: str = Query(None)):    
    if not os.path.exists(DB_PATH):
        return {"error": "Database file not found"}

    conn = sqlite3.connect(DB_PATH)
    try:
        if search:
            query = """
                SELECT * FROM accounts 
                WHERE "USDOT_Number" LIKE ? OR "Company_Name" LIKE ?
            """
            search_param = f"%{search}%"
            df = pd.read_sql_query(query, conn, params=[search_param, search_param])
        else:
            query = "SELECT * FROM accounts LIMIT 50"
            df = pd.read_sql_query(query, conn)
            
        df = df.fillna("")
        
        return df.to_dict(orient="records")
        
    except Exception as e:
        print("\n" + "="*50)
        print(f"The error is{str(e)}")
        print("="*50 + "\n")
        return {"error": "Internal Error", "details": str(e)}
        
    finally:
        conn.close()
        
@app.get("/api/v1/accounts/{usdot_number}")
def get_account_detail(usdot_number: str):
    conn = sqlite3.connect(DB_PATH)
    
    try:
        query = 'SELECT * FROM accounts WHERE "USDOT_Number" = ?'
        df = pd.read_sql_query(query, conn, params=[usdot_number])
        
        if df.empty:
            raise HTTPException(status_code=404, detail="Lead not found")
            
        df = df.fillna("")
        # Retornamos solo el primer registro encontrado (un diccionario, no una lista)
        return df.to_dict(orient="records")[0]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()