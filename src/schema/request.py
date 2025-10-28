from pydantic import BaseModel

class CreateToDoRequest(BaseModel):
    contents: str
    is_done: bool = False


    class Config:
        orm_mode = True

#request.py
class SignUpRequest(BaseModel):
    username : str
    password : str


#request.py
class LoginRequest(BaseModel):
    username : str
    password : str