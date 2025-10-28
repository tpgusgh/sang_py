from typing import List
from pydantic import BaseModel

class ToDoSchema(BaseModel):
    id: int
    contents: str
    is_done: bool

    class Config:
        orm_mode = True

class ToDoListSchema(BaseModel):
    todos: List[ToDoSchema]


class UserSchema(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

class CreateToDoRequest(BaseModel):
    contents: str
    is_done: bool = False

class UpdateToDoRequest(BaseModel):
    is_done: bool

class JWTResponse(BaseModel):
    access_token: str
