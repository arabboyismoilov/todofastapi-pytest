from app.db import AsyncSessionLocal
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from fastapi import Depends


async def get_db():
    async with AsyncSessionLocal() as db:
        yield db

    
DBDep = Annotated[AsyncSession, Depends(get_db)]