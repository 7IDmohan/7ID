from fastapi import FastAPI
from sqlalchemy import text
from app.api import books, categories
from app.db.database import engine
from app.db import models

# Создаем таблицы в базе данных
print("Создаем таблицы в PostgreSQL...")
try:
    models.Base.metadata.create_all(bind=engine)
    print("Таблицы успешно созданы!")
    
    # Тестовый запрос
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public'"))
        table_count = result.scalar()
        print(f"📋 Создано таблиц: {table_count}")
        
except Exception as e:
    print(f"Ошибка: {e}")
    print("\nВозможные решения:")
    print("1. Проверь что PostgreSQL запущен: sudo service postgresql status")
    print("2. Проверь .env файл: cat .env")
    print("3. Проверь подключение: psql -h localhost -U octagon -d bookdb -W")
    raise

# Создаем приложение FastAPI
app = FastAPI(
    title="Book API",
    description="API для управления книгами и категориями",
    version="1.0.0"
)

# Подключаем маршруты
app.include_router(categories.router, prefix="/categories", tags=["categories"])
app.include_router(books.router, prefix="/books", tags=["books"])

# Главная страница
@app.get("/")
def read_root():
    return {
        "message": "Добро пожаловать в Book API с PostgreSQL!",
        "database": "PostgreSQL",
        "docs": "/docs",
        "endpoints": {
            "categories": "/categories",
            "books": "/books"
        }
    }

# Проверка работоспособности
@app.get("/health")
def health_check():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "OK", "database": "connected"}
    except Exception as e:
        return {"status": "WARNING", "database": "disconnected", "error": str(e)}
