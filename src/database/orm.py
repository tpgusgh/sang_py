from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, Session
from schema.request import CreateToDoRequest

Base = declarative_base()

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(256), nullable=False)
    password = Column(String(256), nullable=False)

    def __repr__(self):
        return f"User(id={self.id}, username={self.username})"


class ToDo(Base):
    __tablename__ = "todo"

    id = Column(Integer, primary_key=True, index=True)
    contents = Column(String(256), nullable=False)
    is_done = Column(Boolean, nullable=False, default=False)
    user_id = Column(Integer, ForeignKey("user.id"))

    def __repr__(self):
        return f"ToDo(id={self.id}, contents={self.contents}, is_done={self.is_done})"

    @classmethod
    def create(cls, request: CreateToDoRequest) -> "ToDo":
        return cls(
            contents=request.contents,
            is_done=request.is_done
        )

    def done(self) -> "ToDo":
        self.is_done = True
        return self

    def undone(self) -> "ToDo":
        self.is_done = False
        return self


# Helper functions (repository는 별도 파일로 관리하는 것을 추천)
def get_todos(session: Session):
    return session.query(ToDo).all()


def get_todo_by_todo_id(session: Session, todo_id: int):
    return session.query(ToDo).filter(ToDo.id == todo_id).first()


def create_todo(session: Session, todo: ToDo):
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo
