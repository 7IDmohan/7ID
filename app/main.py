# app/main.py
from app.db.db import get_db
from app.db.crud import get_categories, get_books
from app.db.models import Category  # Добавляем импорт Category
from sqlalchemy.orm import Session

def main():
    db: Session = next(get_db())
    
    print("КНИГИ И КАТЕГОРИИ В БАЗЕ ДАННЫХ")
    print("=" * 50)
    
    # Категории
    categories = get_categories(db)
    print("\nКАТЕГОРИИ:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat.title}")
    
    # Книги
    books = get_books(db)
    print(f"\nКНИГИ (всего {len(books)}):")
    
    for book in books:
        # Получаем название категории
        category = db.query(Category).filter(Category.id == book.category_id).first()
        category_name = category.title if category else "Неизвестно"
        
        print(f"\n  Название: {book.title}")
        print(f"  Описание: {book.description}")
        print(f"  Цена: {book.price} руб.")
        print(f"  Категория: {category_name}")
    
    db.close()

if __name__ == "__main__":
    main()