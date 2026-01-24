from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from uuid import UUID

from schemas.todo_schema import CreateTodo, UpdateTodo
from models.todo_model import Todo
from typing import List


class TodoNotFoundError(Exception):
    pass

async def create_todo(db: AsyncSession, data: CreateTodo, user_id: UUID) -> Todo:
    # 1. Create Todo object (ownership enforced here)
    todo = Todo(
        title=data.title,
        description=data.description,
        user_id=user_id
    )
    # 2. Add to session
    db.add(todo)

    # 3. Commit to save in DB
    await db.commit()

    # 4. Refresh to get generated fields (id, timestamps)
    await db.refresh(todo)

    # 5. Return ORM object
    return todo


async def update_todo(
        db: AsyncSession,
        todo_id: UUID,
        data: UpdateTodo,
        user_id: UUID
) -> Todo:
    stmt = select(Todo).where(
        Todo.id == todo_id,
        Todo.user_id == user_id
    )
    result = await db.execute(stmt)
    todo = result.scalar_one_or_none()

    if not todo:
        raise TodoNotFoundError("Todo not found")

    # Partial update (only update provide fields)
    if data.title is not None:
        todo.title = data.title

    if data.description is not None:
        todo.description = data.description

    await db.commit()
    await db.refresh(todo)

    return todo

async def mark_todo_complete(
    db: AsyncSession,
    todo_id: UUID,
    user_id: UUID
) -> Todo:
    stmt = select(Todo).where(
        Todo.id == todo_id,
        Todo.user_id == user_id
    )
    result = await db.execute(stmt)
    todo = result.scalar_one_or_none()

    if not todo:
        raise TodoNotFoundError("Todo not found")

    if todo.is_completed:
        return todo

    todo.is_completed = True

    await db.commit()
    await db.refresh(todo)

    return todo

async def get_user_todos(
    db: AsyncSession,
    user_id: UUID,
    limit: int = 10,
    offset: int = 0
) -> List[Todo]:
    # 1. Build ownership safe query
    stmt = (
        select(Todo)
        .where(Todo.user_id == user_id)
        .order_by(desc(Todo.created_at)) # newest first
        .limit(limit)
        .offset(offset)
    )

    result = await db.execute(stmt)

    todos = result.scalars().all()

    return todos


async def delete_todo(
    db: AsyncSession,
    todo_id: UUID,
    user_id: UUID
):
    stmt = select(Todo).where(
        Todo.id == todo_id,
        Todo.user_id == user_id
    )
    result = await db.execute(stmt)
    todo = result.scalar_one_or_none()

    if not todo:
        raise TodoNotFoundError("Todo not found")

    await db.delete(todo)
    await db.commit()

    return todo

