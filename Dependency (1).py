from fastapi import FastAPI , Depends , Header , HTTPException

app = FastAPI()

def verify_token(token : str = Header(None)):
    if token != "myToken":
        raise HTTPException(
            status_code =  401 , 
            detail = "unauthorized"
        )
    return{
        "message" : "authorized user"
    }

@app.get("/secret_code")
def secret_code(data = Depends(verify_token)):
    return{
        "message" : "secure data access" ,
        "user" : data
    }


# def common_logic(a : int , b : int):
#     sum = a + b
#     return{
#         "message" : "common logic created" , 
#         "sum is" : sum
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

# @app.get("/cal")
# def cal(x : int , y : int , data = Depends(common_logic)):
#     mul = x * y
#     div = x / y
    
#     return {"data": data, "mul": mul, "div": div}