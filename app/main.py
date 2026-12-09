from fastapi import FastAPI,Depends
from  app.schemas.task import TaskResponse, TaskCreate
from app.database import Base, engine, get_db
from app.models.task import Task
from app.models import task
from sqlalchemy.orm import Session
Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def root():
        return {"message":"welcome to task manager"}

@app.get("/about")
def about():
        return{"message":"this app is created by drPink.this app can track your tasks."}

@app.post("/tasks")
def create_task(task_data:TaskCreate, db:Session = Depends (get_db)):
        new_task = Task(title=task_data.title, description=task_data.description, completed=task_data.completed)
        db.add(new_task)
        db.commit()
        return new_task
@app.get("/tasks/all")
def get_tasks(db:Session =   Depends(get_db)):
        get_tasks = db.query(task.Task).all()
        return get_tasks

@app.get("/tasks/{task_id}")
def get_task(task_id:int, db:Session  = Depends(get_db)):
        get_task = db.query(task.Task).filter(task.Task.id == task_id).first()
        return get_task

@app.put("/tasks/{task_id}")
def update_task(task_id:int, task_data:TaskCreate, db:Session = Depends(get_db)):
        exisiting_task = db.query(task.Task).filter(task.Task.id == task_id).first()
        if exisiting_task is None:
                return{"message":"sorry that task doent exist!"}
        exisiting_task.title =  task_data.title
        exisiting_task.description = task_data.description
        db.commit()
        db.refresh(exisiting_task)
        return exisiting_task

@app.delete("task/{task_id}")
def delete_task(task_id:int, task_data:TaskCreate, db:Session = Depends(get_db)):
    exisiting_task = db.query(task.Task).filter(task.Task.id == task_id).first()
    if exisiting_task is None:
        return "die all of you!"
    db.delete(exisiting_task)
    db.commit()
    return "task deleted!"