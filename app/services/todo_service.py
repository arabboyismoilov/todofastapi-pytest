from fastapi import HTTPException
from app.db import Todo
from sqlalchemy import select
from app.schemas.todo_schemas import TodoCreate, TodoUpdate
from app.schemas.auth_schemas import LoggedUser
from sqlalchemy.ext.asyncio import AsyncSession


async def handle_get_all(current_user: LoggedUser, db: AsyncSession):
    result = await db.execute(select(Todo).where(Todo.user_id == current_user.user_id))
    return result.scalars().all()


async def handle_create_todo(data: TodoCreate, current_user: LoggedUser, db: AsyncSession):
    todo = Todo(title=data.title, user_id=current_user.user_id)
    db.add(todo)
    await db.commit()
    return todo


async def handle_get_todo(todo_id: int, current_user: LoggedUser, db: AsyncSession):
    result = await db.execute(select(Todo).where(Todo.id==todo_id))
    todo = result.scalar_one_or_none()
    if not todo: 
        raise HTTPException(status_code=404, detail="Todo not found")

    if todo.user_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    
    return todo
    

async def handle_delete_todo(todo_id: int, current_user: LoggedUser, db: AsyncSession):
    result = await db.execute(select(Todo).where(Todo.id==todo_id))
    todo = result.scalar_one_or_none()
    
    if not todo: 
        raise HTTPException(status_code=404, detail="Todo not found")

    if todo.user_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Not allowed")

    await db.delete(todo)
    await db.commit()


async def handle_update_todo(todo_id: int, data: TodoUpdate, current_user: LoggedUser, db: AsyncSession):
    result = await db.execute(select(Todo).where(Todo.id==todo_id))
    todo = result.scalar_one_or_none()

    if not todo: 
        raise HTTPException(status_code=404, detail="Todo not found")

    if todo.user_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Not allowed")

    updated_data = data.model_dump(exclude_unset=True)
    for k, v in updated_data.items():
        setattr(todo, k, v)
    
    await db.commit()
    return todo