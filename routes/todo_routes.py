from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from db.database import get_db
from typing import List
from schemas.todo_schema import CreateTodo, UpdateTodo, TodoCreateResponse, TodoUpdateResponse, TodoDeleteResponse, TodoListResponse
from services.todo_service import create_todo, update_todo, delete_todo, get_user_todos, mark_todo_complete
from models.user_model import User
from core.dependencies import get_current_user

router = APIRouter(prefix="/api/v1/todo", tags=["Todo"])

@router.post("/create", response_model=TodoCreateResponse)
async def create_todo_route(
    data: CreateTodo,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    todo = await create_todo(db, data, current_user.id)

    return {
        "message": "Todo created successfully",
        "todo": todo
    }

@router.patch("/update/{todo_id}", response_model=TodoUpdateResponse)
async def update_todo_route(
        todo_id: UUID,
        data: UpdateTodo,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user),
):
    updated_todo = await update_todo(db, todo_id, data, current_user.id)
    return {
        "message": "Todo updated successfully",
        "todo": updated_todo
    }

@router.patch("/mark-complete/{todo_id}", response_model=TodoUpdateResponse)
async def mark_todo_complete_route(
    todo_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    todo = await mark_todo_complete(db, todo_id, current_user.id)
    return {
        "message": "Todo marked completed",
        "todo": todo
    }

@router.delete("/{todo_id}", status_code=204)
async def delete_todo_route(
    todo_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await delete_todo(db, todo_id, current_user.id)
    return {"message": "Todo deleted successfully"}

@router.get("/", response_model=TodoListResponse)
async def list_todos(
    limit: int = 10,
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    todos = await get_user_todos(db, current_user.id, limit, offset)

    return {
        "message": "Todos fetched successfully",
        "todos": todos
    }
