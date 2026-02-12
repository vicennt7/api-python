from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI(
    title="API FastAPI Exemplo",
    description="API simples de tarefas com armazenamento em memoria.",
    version="1.0.0",
)


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120, description="Titulo da tarefa")
    done: bool = Field(default=False, description="Define se a tarefa foi concluida")


class Task(TaskCreate):
    id: int
    created_at: datetime


tasks_db: Dict[int, Task] = {}
next_id = 1


@app.get("/")
def healthcheck() -> dict:
    return {"status": "ok", "message": "API FastAPI rodando"}


@app.get("/tasks", response_model=List[Task])
def list_tasks() -> List[Task]:
    return list(tasks_db.values())


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa nao encontrada")
    return task


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate) -> Task:
    global next_id
    task = Task(id=next_id, created_at=datetime.utcnow(), **payload.model_dump())
    tasks_db[next_id] = task
    next_id += 1
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskCreate) -> Task:
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa nao encontrada")

    updated = Task(
        id=task.id,
        created_at=task.created_at,
        **payload.model_dump(),
    )
    tasks_db[task_id] = updated
    return updated


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int) -> None:
    if task_id not in tasks_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa nao encontrada")
    del tasks_db[task_id]
