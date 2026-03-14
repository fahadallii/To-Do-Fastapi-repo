from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
 
import models, schemas, crud
from database import engine, get_db
 
models.Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="Todo API")
 
app.mount("/static", StaticFiles(directory="static"), name="static")
 
 
@app.get("/")
def root():
    return FileResponse("static/index.html")
 
 
@app.get("/tasks", response_model=List[schemas.Task])
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_all_tasks(db)
 
 
@app.post("/tasks", response_model=schemas.Task, status_code=201)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)
 
 
@app.patch("/tasks/{task_id}", response_model=schemas.Task)
def toggle_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.toggle_complete(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
 
 
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    success = crud.delete_task(db, task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    


 




