from fastapi import FastAPI, Depends
from typing import Annotated
from .routes.products_route import router
from .database.database import engine
from .models.models import Base
from fastapi.middleware.cors import CORSMiddleware

async def create_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

app = FastAPI(
    dependencies=[Depends(create_tables, scope="lifespan")]
)

origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router=router)