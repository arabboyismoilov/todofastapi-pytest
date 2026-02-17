from fastapi import HTTPException
from app.db import User
from sqlalchemy import select
from app.schemas.auth_schemas import SignUpDto, LoginDto
from app.core.security import hash_password, verify_password, create_access_token
from sqlalchemy.ext.asyncio import AsyncSession
import logging

logger = logging.getLogger(__name__)

async def handle_signup(data: SignUpDto, db: AsyncSession):
    result = await db.execute(select(User).where(User.username == data.username))
    user = result.scalar_one_or_none()
    if user:
        logger.warning("User tried to sign in with existing username %s", data.username)
        raise HTTPException(status_code=409, detail="User already exist")

    hashed_password = hash_password(data.password)
    user = User(username=data.username, hashed_password=hashed_password)
    db.add(user)
    await db.commit()

    logger.info("User with id %s and username %s signed up", user.id, user.username)

    return user


async def handle_login(data: LoginDto, db: AsyncSession):
    result = await db.execute(select(User).where(User.username == data.username))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401, detail="Username or password is invalid")

    
    if not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Username or password is invalid")
    
    return {
        "access_token": create_access_token(user_id=user.id)
    }
