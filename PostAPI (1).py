from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Data format with Pydantic model
class User(BaseModel):
    name:str
    age:int

#Displaying user details
@app.post("/create_user")
def create_user(user:User) :
    return{
        
        "Data" : user
            
    }