import sqlite3
from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

conn = sqlite3.connect("test.db", check_same_thread = False)

Cursor = conn.cursor()

Cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMARY KEY,
        title TEXT,
        completed TEXT
    )
""")

conn.commit()

@app.get("/")
def home():
    return{
        "message" : "SQLite created successfully"
    }

class User(BaseModel):
    id : int
    title : str
    completed : str

@app.post("/create_user")
def create_user(user:User) :
    return{
        
        "Data" : user
            
    }

@app.get("/user/{id}")
def user(user : User , id : int):
    return{
        "message" : "SQLite created successfully", 
        "data" : user
    }
