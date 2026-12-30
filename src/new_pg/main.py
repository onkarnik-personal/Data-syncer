from fastapi import FastAPI, Depends
from typing import Annotated
from .routes.products_route import router
from .database.database import engine
from .models.models import Base

async def create_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

app = FastAPI(
    dependencies=[Depends(create_tables, scope="lifespan")]
)

app.include_router(router=router)