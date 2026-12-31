from fastapi import Depends
from typing import Annotated
from sqlalchemy.ext.asyncio import create_async_engine,AsyncConnection, async_sessionmaker, AsyncSession
from dotenv import load_dotenv
import os


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not defined")

# echo=True for query logging.
engine = create_async_engine(DATABASE_URL)

async def get_db_connection():
    async with engine.connect() as connection:
        yield connection

DbConnection = Annotated[AsyncConnection, Depends(get_db_connection)]

