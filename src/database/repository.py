from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select, delete
from fastapi import Depends
from database.connection import get_db   # ✅ DB 세션 의존성 가져오기
from database.orm import ToDo, User

# 함수형 CRUD
def get_todo_by_todo_id(session: Session, todo_id: int) -> ToDo | None:
    return session.scalar(select(ToDo).where(ToDo.id == todo_id))

def create_todo(session: Session, todo: ToDo) -> ToDo:
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

def update_todo(session: Session, todo: ToDo, new_is_done: bool) -> ToDo:
    todo.is_done = new_is_done
    session.commit()
    session.refresh(todo)
    return todo

def delete_todo(session: Session, todo_id: int) -> None:
    session.execute(delete(ToDo).where(ToDo.id == todo_id))
    session.commit()

def get_todos(session: Session) -> List[ToDo]:
    return list(session.scalars(select(ToDo)))


# 클래스형 CRUD
class ToDoRepository:
    def __init__(self, session: Session = Depends(get_db)):  # ✅ 수정
        self.session = session

    def get_todos(self) -> List[ToDo]:
        return list(self.session.scalars(select(ToDo)))

    def get_todo_by_todo_id(self, todo_id: int) -> ToDo | None:
        return self.session.scalar(select(ToDo).where(ToDo.id == todo_id))

    def create_todo(self, todo: ToDo) -> ToDo:
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def update_todo(self, todo: ToDo, new_is_done: bool) -> ToDo:
        todo.is_done = new_is_done
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def delete_todo(self, todo_id: int) -> None:
        self.session.execute(delete(ToDo).where(ToDo.id == todo_id))
        self.session.commit()


class UserRepository:
    def __init__(self, session: Session = Depends(get_db)):
        self.session = session

    def get_user_by_username(self, username: str) -> User | None:
        return self.session.scalar(select(User).where(User.username == username))

    def create_user(self, user: User) -> User:
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user
