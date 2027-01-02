from fastapi import Depends
from typing import Annotated
from sqlalchemy.ext.asyncio import create_async_engine,AsyncConnection, async_sessionmaker, AsyncSession
from dotenv import load_dotenv
import os


load_dotenv()

POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")

DATABASE_URL = f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}/{POSTGRES_DB}"

engine = create_async_engine(DATABASE_URL)

async def get_db_connection():
    async with engine.connect() as connection:
        yield connection

DbConnection = Annotated[AsyncConnection, Depends(get_db_connection)]

