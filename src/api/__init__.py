from typing import List
from pydantic import BaseModel

# POST 요청 시 body 데이터
class CreateToDoRequest(BaseModel):
    contents: str
    is_done: bool = False  # 기본값 False

# 단일 ToDo 반환용
class ToDoSchema(BaseModel):
    id: int
    contents: str
    is_done: bool

    class Config:
        orm_mode = True  # SQLAlchemy ORM 객체를 바로 Pydantic으로 변환 가능

# 여러 ToDo 반환용
class ToDoListSchema(BaseModel):
    todos: List[ToDoSchema]
