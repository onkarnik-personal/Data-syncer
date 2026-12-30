from fastapi import APIRouter, Query, Depends
from typing import Annotated

from sqlalchemy import text
from ..schemas.schemas import ProductResponse
from ..database.database import DbConnection
from ..database.session import DbSession
from ..services import product_service

Skip = Annotated[int, Query( example=0)]
Limit = Annotated[int, Query(example=10)]

router = APIRouter()

@router.get("/data", response_model=ProductResponse)
async def get_data(
    skip: Skip = 0 , 
    limit: Limit = 10,
):
    return await product_service.fetch_data(skip=skip, limit=limit)

@router.post("/sync")
async def create_data(
    session: DbSession,
    count: Annotated[int, Query(ge=0)]
):
    response = await product_service.post_data(session=session, count=count)
    return response
    
@router.get("/health/db")
async def get_health_db(connection: DbConnection):
    t = text("select 1")
    res = await connection.execute(t)
    return {
        "database": "connected",
        "result": res.scalar_one()
}