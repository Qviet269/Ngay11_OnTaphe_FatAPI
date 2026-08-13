from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from schemas.book_schema import BookCreateSchema, BookUpdateSchema, BookResponseSchema
from services.book_service import (
    get_all_books, get_book_by_id, create_book, update_book, delete_book,
    search_books, borrow_warning, top_borrowed
)

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])

@router.post("/", response_model=BookResponseSchema, status_code=201)
def create_new_book(book_in: BookCreateSchema, db: Session = Depends(get_db)):
    return create_book(db, book_in)

@router.get("/", response_model=list[BookResponseSchema])
def list_books(db: Session = Depends(get_db)):
    return get_all_books(db)

@router.get("/{book_id}", response_model=BookResponseSchema)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Sách không tồn tại trong hệ thống")
    return book

@router.put("/{book_id}", response_model=BookResponseSchema)
def update_existing_book(book_id: int, book_in: BookUpdateSchema, db: Session = Depends(get_db)):
    updated = update_book(db, book_id, book_in)
    if not updated:
        raise HTTPException(status_code=404, detail="Sách không tồn tại trong hệ thống")
    return updated

@router.delete("/{book_id}")
def delete_existing_book(book_id: int, db: Session = Depends(get_db)):
    success = delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Sách không tồn tại trong hệ thống")
    return {"message": f"Đã xóa thành công sách ID {book_id}"}

# Nâng cao
@router.get("/search", response_model=list[BookResponseSchema])
def search_books_api(query: str = Query(..., description="Từ khóa tìm kiếm"), db: Session = Depends(get_db)):
    return search_books(db, query)

@router.get("/borrow-warning", response_model=list[BookResponseSchema])
def borrow_warning_api(threshold: int = Query(5, description="Ngưỡng cảnh báo số lượng sách"), db: Session = Depends(get_db)):
    return borrow_warning(db, threshold)

@router.get("/top-borrowed", response_model=list[BookResponseSchema])
def top_borrowed_api(limit: int = Query(5, description="Số lượng sách top mượn nhiều nhất"), db: Session = Depends(get_db)):
    return top_borrowed(db, limit)
