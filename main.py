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
        return "Created Task"
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))



@app.get("/tasks")
async def list_task():
    return manager.list_tasks()

@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    return manager.update_task(task_id, task.title, task.priority)

@app.put("tasks/{task_id}/complete")
async def mark_task(task_id: int):
    return manager.mark_complete(task_id)

@app.delete("tasks/{task_id}")
async def mark_task(task_id: int):
    return manager.delete_task(task_id)