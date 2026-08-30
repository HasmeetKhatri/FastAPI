from fastapi import FastAPI, Path, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()

todos = []

class Todo(BaseModel):
    id: int
    title: str
    done: bool

@app.post("/todos")
def add_task(todo: Todo):
    todos.append(todo)
    return {"message": "task created", "data": todo}

@app.get("/todos")
def view_tasks():
    return todos

@app.get("/todo{todo_id}")
def view_task(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo

    raise HTTPException(status_code=404, detail="Not found")

