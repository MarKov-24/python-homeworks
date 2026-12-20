from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from app.config import get_database_url
from app.models import Base

# pool_pre_ping перевіряє, чи «живе» з'єднання перед використанням з пулу
engine = create_engine(get_database_url(), pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def init_db() -> None:
    # Створює таблиці в БД, якщо їх ще немає
    Base.metadata.create_all(bind=engine)


def get_session() -> Session:
    return SessionLocal()