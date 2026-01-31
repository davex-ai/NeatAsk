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
    manager.add_task(task.title, task.priority)
    return "Created Task"


@app.get("/tasks")
async def list_task():
    return manager.list_tasks()

@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    return manager.update_task(task_id, task.title, task.priority)