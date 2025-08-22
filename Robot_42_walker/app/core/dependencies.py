"""
    全局依赖项
"""
from databases import Database
from app.core.config import DATABASE_URL

async def get_db() -> Database:
    async with Database(DATABASE_URL) as database:
        yield database
