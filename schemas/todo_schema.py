from pydantic import BaseModel
from typing import Optional

class CreateTodo (BaseModel):
    title: str
    description: str
    is_completed: Optional[bool] = None

class TodoResponse (BaseModel):
    title: str
    description: str
    is_completed: bool

class UpdateTodo (BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None
