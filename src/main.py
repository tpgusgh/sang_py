import app
from fastapi import FastAPI, HTTPException, Depends, Body
from api import CreateToDoRequest
from database.orm import ToDo, create_todo, get_todo_by_todo_id, get_todos
from database.connection import get_db
from api import ToDoSchema
from typing import List
from sqlalchemy.orm import Session
from database.repository import get_todo_by_todo_id
from api import todo

app.include_router(todo.router)
app = FastAPI()

@app.get("/")
def health_check_handler():
    return {"ping": "pong"}

@app.get("/todos", status_code=200, response_model=List[ToDoSchema])
def get_todos_handler(
        order: str | None = None,
        session: Session = Depends(get_db),
) -> List[ToDo]:
    todos: List[ToDo] = get_todos(session=session)
    if order and order == "DESC":
        return todos[::-1]
    return todos

@app.get("/todos/{todo_id}", status_code=200, response_model=ToDoSchema)
def get_todo_handler(
        todo_id: int,
        session: Session = Depends(get_db),
) -> ToDoSchema:
    todo: ToDo | None = get_todo_by_todo_id(session=session, todo_id=todo_id)
    if todo:
        return ToDoSchema.from_orm(todo)
    raise HTTPException(status_code=404, detail="ToDo Not Found")

@app.post("/todos", status_code=201, response_model=ToDoSchema)
def create_todo_handler(
        request: CreateToDoRequest,
        session: Session = Depends(get_db),
):
    todo: ToDo = ToDo.create(request=request)
    todo: ToDo = create_todo(session=session, todo=todo)
    return ToDoSchema.from_orm(todo)

@app.patch("/todos/{todo_id}", status_code=200, response_model=ToDoSchema)
def update_todo_handler(
        todo_id: int,
        is_done: bool = Body(..., embed=True),
        session: Session = Depends(get_db),
):
    todo: ToDo | None = get_todo_by_todo_id(session=session, todo_id=todo_id)
    if todo:
        todo.is_done = is_done
        session.commit()
        return ToDoSchema.from_orm(todo)
    raise HTTPException(status_code=404, detail="ToDo Not Found")

@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo_handler(
        todo_id: int,
        session: Session = Depends(get_db),
):
    todo: ToDo | None = get_todo_by_todo_id(session=session, todo_id=todo_id)
    if todo:
        session.delete(todo)
        session.commit()
        return
    raise HTTPException(status_code=404, detail="ToDo Not Found")