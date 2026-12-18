from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.dal.database import get_db
from app.bll.library_service import LibraryService

router = APIRouter()

class ReaderCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    phone: str | None = None
    email: str | None = None

class LoanCreate(BaseModel):
    reader_id: int
    employee_id: int
    copy_id: int
    due_date: datetime

class ReturnCreate(BaseModel):
    employee_id: int
    condition: str = "good"

@router.get("/")
def home():
    return {"message": "Информационная система управления библиотекой", "docs": "/docs"}

@router.get("/books")
def get_books(db: Session = Depends(get_db)):
    books = LibraryService(db).list_books()
    return [{"book_id": b.book_id, "title": b.title, "isbn": b.isbn,
             "publication_year": b.publication_year, "genre_id": b.genre_id,
             "publisher_id": b.publisher_id} for b in books]

@router.post("/readers", status_code=201)
def create_reader(data: ReaderCreate, db: Session = Depends(get_db)):
    try:
        r = LibraryService(db).create_reader(data.full_name, data.phone, data.email)
        return {"reader_id": r.reader_id, "full_name": r.full_name}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/loans", status_code=201)
def issue_book(data: LoanCreate, db: Session = Depends(get_db)):
    try:
        loan = LibraryService(db).issue_book(data.reader_id, data.employee_id, data.copy_id, data.due_date)
        return {"loan_id": loan.loan_id, "copy_id": loan.copy_id, "due_date": loan.due_date}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/returns/{loan_id}", status_code=201)
def return_book(loan_id: int, data: ReturnCreate, db: Session = Depends(get_db)):
    try:
        item = LibraryService(db).return_book(loan_id, data.employee_id, data.condition)
        return {"return_id": item.return_id, "loan_id": item.loan_id, "return_date": item.return_date}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
