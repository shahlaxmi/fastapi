from fastapi import FastAPI , status
from pydantic import BaseModel

app = FastAPI();

class User(BaseModel):
    name : str
    age : int
    password : str

class userResponse(BaseModel):
    name : str
    age : int

@app.get("/user" , response_model = userResponse)
def get_user():
    return{
        "name" : "Aashutosh" ,
        "age" : 21 ,
        "password" : "123456"
        
    }

@app.post("/create_user" , status_code = status.HTTP_201_CREATED)
def create_user(user:User):
    return{
        "message" : "user created" ,
        "data" : user
    }
