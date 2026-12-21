import os
from sqlite3 import IntegrityError
from dotenv import load_dotenv
from sqlalchemy import Column, create_engine, text, column, String, Integer
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker, session
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker
)


load_dotenv()
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
print(SQLALCHEMY_DATABASE_URL)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False)


class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSession() as session:
        yield session