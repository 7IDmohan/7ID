from app.db.db import engine, Base
from app.db.models import Category, Book
from app.db.crud import create_category, create_book
from sqlalchemy.orm import Session

def init_database():
    Base.metadata.create_all(bind=engine)
    db = Session(bind=engine)
    
    category1 = create_category(db, title="Философия")

    create_book(db, 
        title="Капитал", 
        description="Карл Маркс", 
        price=1200.00, 
        category_id=category1.id,
        url="https://example.com/kapital"
    )

    create_book(db, 
        title="Диалектический материализм", 
        description="Морис Корнфорт", 
        price=950.00, 
        category_id=category1.id,
        url="https://example.com/diamat"
    )

    category2 = create_category(db, title="Политэкономия")

    create_book(db, 
        title="Манифест Коммунистической партии", 
        description="Маркс и Энгельс", 
        price=500.00, 
        category_id=category2.id,
        url="https://example.com/manifest"
    )

    create_book(db, 
        title="Теория прибавочной стоимости", 
        description="Карл Маркс", 
        price=850.00, 
        category_id=category2.id,
        url="https://example.com/value"
    )
  
    db.close()
    print("База данных заполнена!")

if __name__ == "__main__":
    init_database()