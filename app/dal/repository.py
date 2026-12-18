from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.entities import Book, Reader, Employee, BookCopy, Loan, BookReturn, Genre, Publisher, Author

class LibraryRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_books(self):
        return list(self.db.scalars(select(Book).order_by(Book.title)).all())

    def get_reader(self, reader_id: int):
        return self.db.get(Reader, reader_id)

    def get_employee(self, employee_id: int):
        return self.db.get(Employee, employee_id)

    def get_copy(self, copy_id: int):
        return self.db.get(BookCopy, copy_id)

    def get_loan(self, loan_id: int):
        return self.db.get(Loan, loan_id)

    def add(self, entity):
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity
