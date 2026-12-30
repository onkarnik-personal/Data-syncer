from typing import Annotated
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from .database import engine
from fastapi import Depends

SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)

async def get_db_session():
    async with SessionLocal() as session:
        yield session

DbSession = Annotated[AsyncSession, Depends(get_db_session)]