from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends , HTTPException

app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args = {"check_same_thread" : False}
)

sessionLocal = sessionmaker(autocommit = False, autoflush = False ,bind = engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(String)
Base.metadata.create_all(bind = engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
async def start_event():
    print("Application is started")

@app.get("/home")
def home(db : Session = Depends(get_db)):
    return{
        "message" : "DB connected fine"
    }

@app.post("/todo")
def create_todo(title : str , completed : bool, db : Session = Depends(get_db)):
    todo = Todo(title = title , completed = "False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "message" : "Items added" , 
        "data" : todo
    }

@app.get("/todos")
def get_todos(db : Session = Depends(get_db),):
    todos = db.query(Todo).all()
        
    return{
        "message" : "Data Fetched",
        "Total" : len(todos),
        "data" : todos
    }

@app.get("/todo/{todo_id}")
def get_todo(todo_id : int , db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    
    if not todo:
        raise HTTPException(
            status_code = 404,
            details = "todo not found"
        )
    return todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id : int, title : str , completed : bool, db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
            raise HTTPException(
                status_code = 404,
                details = "todo not found"
            )
    
    todo.title = title
    todo.completed = completed
    
    db.commit()
    db.refresh(todo)
    
    return {
        "message" : "Data updated",
        "Data" : todo
    }

@app.delete("/del/{todo_id}")
def delete_todos(todo_id : int , db : Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(status_code = 404, detail = "todo not found")
    
    db.delete(todo)
    db.commit()
    
    return {
        "message" : "Data deleted"
    }
