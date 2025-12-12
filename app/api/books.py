from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.database import get_db
from app.db import crud, schemas

router = APIRouter()

@router.post("/", response_model=schemas.Book, status_code=status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    if book.category_id:
        category = crud.get_category(db, book.category_id)
        if not category:
            raise HTTPException(status_code=400, detail="Указанная категория не существует")
    
    return crud.create_book(db, book.model_dump())

@router.get("/", response_model=List[schemas.Book])
def read_books(skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=1000),
               category_id: Optional[int] = Query(None, description="Фильтр по категории"),
               db: Session = Depends(get_db)):
    books = crud.get_books(db, skip=skip, limit=limit, category_id=category_id)
    return books

@router.get("/{book_id}", response_model=schemas.Book)
def read_book(book_id: int, db: Session = Depends(get_db)):
    db_book = crud.get_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return db_book

@router.put("/{book_id}", response_model=schemas.Book)
def update_book(book_id: int, book_update: schemas.BookUpdate, db: Session = Depends(get_db)):
    if book_update.category_id is not None:
        category = crud.get_category(db, book_update.category_id)
        if not category:
            raise HTTPException(status_code=400, detail="Указанная категория не существует")
    
    db_book = crud.update_book(db, book_id, book_update.model_dump(exclude_unset=True))
    if db_book is None:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return db_book

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    success = crud.delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Книга не найдена")
