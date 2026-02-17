from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.schemas.todo_schemas import TodoCreate, TodoResponse, TodoUpdate
from app.dependencies import DBDep, CurrentUserDep
from app.services import todo_service

router = APIRouter(tags=['Todos'])


@router.get("/todos", response_model=list[TodoResponse])
async def get_all_todos(current_user: CurrentUserDep, db: DBDep):
    result = await todo_service.handle_get_all(current_user, db)
    return result


@router.post("/todos", response_model=TodoResponse)
async def create_todo(data: TodoCreate, current_user: CurrentUserDep, db: DBDep):
    result = await todo_service.handle_create_todo(data, current_user, db)
    return result


@router.get("/todos/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: int, current_user: CurrentUserDep, db: DBDep):
    result = await todo_service.handle_get_todo(todo_id, current_user, db)
    return result


@router.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: int, current_user: CurrentUserDep, db: DBDep):
    result = await todo_service.handle_delete_todo(todo_id, current_user, db)
    return result


@router.patch("/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, data: TodoUpdate, current_user: CurrentUserDep, db: DBDep):
    result = await todo_service.handle_update_todo(todo_id, data, current_user, db)
    return result