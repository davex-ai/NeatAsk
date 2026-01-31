from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from todo import TodoManager

app = FastAPI()
manager = TodoManager()

class TaskCreate(BaseModel):
    title: str
    priority: int

class TaskUpdate(BaseModel):
    title: str
    priority: int

@app.post("/tasks")
async def create_task(task: TaskCreate):
    try:
        manager.add_task(task.title, task.priority)
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return "Created Task"

@app.get("/")
async def index():
    return {"Hello": "World"}

@app.get("/tasks")
async def list_task():
    return [task.to_dict() for task in manager.list_tasks()]

@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    try:
        return manager.update_task(task_id, task.title, task.priority)
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/tasks/{task_id}/complete")
async def mark_task(task_id: int):
    try:
        return manager.mark_complete(task_id)
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/tasks/{task_id}")
async def mark_task(task_id: int):
    try:
        return manager.delete_task(task_id)
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))