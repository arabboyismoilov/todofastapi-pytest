from fastapi import APIRouter
from app.schemas.auth_schemas import SignUpDto, UserResponse, LoginResponseDto, LoginDto
from app.dependencies.db import DBDep
from app.services import auth_service


router = APIRouter(tags=['Auth'])


@router.post("/signup", response_model=UserResponse)
async def sign_up(data: SignUpDto, db: DBDep):
    result = await auth_service.handle_signup(data, db)
    return result


@router.post("/login", response_model=LoginResponseDto)
async def login(data: LoginDto, db: DBDep):
    result = await auth_service.handle_login(data, db)
    return result