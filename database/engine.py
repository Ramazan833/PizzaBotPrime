import os
from pathlib import Path
from shutil import copyfile
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from database.models import Base
from database.orm_query import orm_add_banner_description, orm_create_categories

from common.texts_for_db import categories, description_for_info_pages


default_url = "sqlite+aiosqlite:///my_base.db"
database_url = os.getenv("DB_LITE") or os.getenv("DB_URL") or default_url

if database_url == default_url and not Path("my_base.db").exists():
    copyfile(Path(__file__).with_name("catalog_seed.db"), "my_base.db")

engine = create_async_engine(database_url)

session_maker = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)



async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
    async with session_maker() as session:
        await orm_create_categories(session, categories)
        await orm_add_banner_description(session, description_for_info_pages)


async def drop_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)