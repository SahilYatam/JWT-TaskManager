from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, List

class CreateTodo (BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)


class UpdateTodo (BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_completed: Optional[bool] = None

class TodoOut (BaseModel):
    id: UUID
    title: str
    description: Optional[str]
    is_completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# -------------------------
# Response Wrappers
# -------------------------

class TodoCreateResponse(BaseModel):
    message: str
    todo: TodoOut

class TodoUpdateResponse(BaseModel):
    message: str
    todo: TodoOut

class TodoDeleteResponse(BaseModel):
    message: str

class TodoListResponse(BaseModel):
    message: str
    todos: List[TodoOut]


