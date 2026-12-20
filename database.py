import os
from sqlite3 import IntegrityError
from dotenv import load_dotenv
from sqlalchemy import Column, create_engine, text, column, String, Integer
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker, session


load_dotenv()
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
print(SQLALCHEMY_DATABASE_URL)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    with SessionLocal() as db:
        yield db