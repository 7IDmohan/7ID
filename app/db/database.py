from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# URL для PostgreSQL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://octagon:12345@localhost/bookdb"
)

print(f"🔌 Подключаемся к PostgreSQL: {DATABASE_URL}")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
