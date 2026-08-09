from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI();

todos = []

class ToDo(BaseModel):
    id : int
    title : str
    completed : bool

@app.post("/todos")
def create_todo(todo:ToDo):
    todos.append(todo);
    return{"message" : "ToDo added" , "Data" : todo}

@app.get("/todos")
def get_todos():
    return todos;

@app.get("/todos/{todo_id}")
def get_todo(todo_id : int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"Error Occured"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id : int , updated_todo : ToDo):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo;
            return{
                "message" : "data updated" ,
                "Data" : updated_todo
            }
    return{"Error Occured"}
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id : int):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return{
                "message" : "data deleted"
            }
    return{"Error Occured"}


