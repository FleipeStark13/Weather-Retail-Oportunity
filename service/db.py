import sqlite3
import os

class Db:
    def __init__(self):
        DB_PATH=os.path.join(os.path.dirname(os.path.abspath(__file__)), "../database", "weather.db")
        self.conn = None
    
        try:
            self.conn = sqlite3.connect(DB_PATH)
        except sqlite3.Error as error:
            print(f"Can't connect to the database - {error}")
    
    def cursor(self):
        if self.conn:
            return self.conn.cursor()
        return None
    
    def commit(self):
        if self.conn:
            return self.conn.commit()
        return None
    
    def close(self):
        if self.conn:
            self.conn.close()
            print("Database fechada!")