from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends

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
