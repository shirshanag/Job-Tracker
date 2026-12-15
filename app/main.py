from fastapi import FastAPI,Depends
from app.core.config import settings
from app.db.session import get_db
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text 

app=FastAPI(title=settings.app_name)

@app.get("/")
async def home():
    return {"message":"Welcome to Job tracker"}

@app.get("/health")
async def health(db:Annotated[AsyncSession,Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"API status":"API is working","Database Status":"DB is working"}

@app.get("/about")
async def about():
    return {"app":"Job Tracker","version":"1.0"}