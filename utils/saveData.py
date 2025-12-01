import sqlite3
from service.db import Db
from dotenv import load_dotenv
import os
from datetime import datetime
def HandleData(max_weather: float, min_weather: float, temp: float):
    load_dotenv()
    
    TABLE_NAME=os.getenv("TABLE_NAME")
    COL_TIME="datetime"
    COL_MAX_WEATHER="max_weather"
    COL_MIN="min_weather"
    COL_TEMP="temp"
    
    
    if TABLE_NAME: 
        conn = Db()
        
        if conn is None:
            return False
        
        cur = conn.cursor()
        
        sql = F"INSERT INTO {TABLE_NAME} ({COL_TIME}, {COL_MAX_WEATHER}, {COL_MIN}, {COL_TEMP}) VALUES (?, ?, ?, ?)"
        
        time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        data = [
            time,
            max_weather,
            min_weather,
            temp
        ]
        
        try:
        
            cur.execute(sql, data)
            conn.commit()
            
            print(f"Resposta")
            return True

        except Exception as err:
            print(f"Erro ao executar data - {err}")
            return False
        
        finally:
            if conn:
                conn.close()