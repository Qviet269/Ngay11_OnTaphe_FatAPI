from sqlalchemy.orm import Session
from models.book_model import BookModel
from schemas.book_schema import BookCreateSchema, BookUpdateSchema

def get_all_books(db: Session):
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def create_book(db: Session, book_in: BookCreateSchema):
    new_book = BookModel(**book_in.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(db: Session, book_id: int, book_in: BookUpdateSchema):
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    update_data = book_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_book, field, value)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int) -> bool:
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True

def search_books(db: Session, query: str):
    books = get_all_books(db)
    q = query.lower()
    return [
        b for b in books
        if q in b.title.lower() or q in b.author.lower() or q in b.category.lower()
    ]

def borrow_warning(db: Session, threshold: int = 5):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()

def top_borrowed(db: Session, limit: int = 5):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
