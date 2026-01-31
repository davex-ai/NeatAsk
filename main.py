import json
import os
from typing import Optional

from fastapi import FastAPI, HTTPException, Query

from models import TaskCreate, TaskUpdate, TaskResponse
from todo import TodoManager

app = FastAPI()
manager = TodoManager()

DATA_FILE = "tasks.json"

@app.on_event("startup")
async def startup_event():
    if os.path.exists(DATA_FILE):
            manager.load_from_file(DATA_FILE)


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump([task.to_dict() for task in manager.list_tasks()], f)

@app.post("/tasks")
async def create_task(task: TaskCreate):
    try:
        manager.add_task(task.title, task.priority)
        save_data()
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return "Created Task"

@app.get("/")
async def index():
    return {"Hello": "World"}


@app.get("/tasks", response_model=list[TaskResponse])
async def list_task(
        completed: Optional[bool] = Query(None),
        priority: Optional[int] = Query(None)
                    ):
    all_tasks = manager.list_tasks()

    if completed is not None:
        all_tasks = [t for t in all_tasks if t.completed == completed]
    if priority is not None:
        all_tasks = [t for t in all_tasks if t.priority == priority]
    return [task.to_dict() for task in all_tasks]


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    try:
        manager.update_task(task_id, task.title, task.priority)
        save_data()
        return {"Status": "ok"}
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.put("/tasks/{task_id}/complete")
async def mark_task(task_id: int):
    try:
       manager.mark_complete(task_id)
       save_data()
       return {"Status": "ok"}
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/tasks/{task_id}")
async def mark_task(task_id: int):
    try:
        manager.delete_task(task_id)
        save_data()
        return {"Status": "ok"}
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))