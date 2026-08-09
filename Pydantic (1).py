from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class User(BaseModel):
#     name: str
#     age: int
#     email: str

# @app.post("/create_user")
# def create_user(user:User):
#     return{
#         "message": "User Created Sucessfully!!!" ,
#         "Data" : user
#     }

#Data format with Pydantic model
class Address(BaseModel):
    city: str
    pincode: int


class User(BaseModel):
    name:str
    age:int
    address: Address

#Displaying user details
@app.post("/create_user")
def create_user(user:User) :
    return{
        
        "Data" : user
            
    }
