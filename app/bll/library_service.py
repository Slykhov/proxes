from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.dal.repository import LibraryRepository
from app.models.entities import Reader, Loan, BookReturn, BookCopy

class LibraryService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = LibraryRepository(db)

    def list_books(self):
        return self.repo.list_books()

    def create_reader(self, full_name: str, phone: str | None, email: str | None):
        if not full_name.strip():
            raise ValueError("ФИО читателя не может быть пустым.")
        return self.repo.add(Reader(full_name=full_name.strip(), phone=phone, email=email))

    def issue_book(self, reader_id: int, employee_id: int, copy_id: int, due_date: datetime):
        reader = self.repo.get_reader(reader_id)
        employee = self.repo.get_employee(employee_id)
        copy = self.repo.get_copy(copy_id)
        if reader is None:
            raise ValueError("Читатель не найден.")
        if employee is None:
            raise ValueError("Сотрудник не найден.")
        if copy is None:
            raise ValueError("Экземпляр книги не найден.")
        if copy.status != "available":
            raise ValueError("Экземпляр уже выдан или недоступен.")
        if due_date.tzinfo is not None:
            due_date = due_date.astimezone(timezone.utc).replace(tzinfo=None)

        if due_date <= datetime.utcnow():
            raise ValueError("Срок возврата должен быть в будущем.")
        copy.status = "issued"
        loan = Loan(reader_id=reader_id, employee_id=employee_id, copy_id=copy_id,
                    loan_date=datetime.utcnow(), due_date=due_date)
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def return_book(self, loan_id: int, employee_id: int, condition: str):
        loan = self.repo.get_loan(loan_id)
        employee = self.repo.get_employee(employee_id)
        if loan is None:
            raise ValueError("Выдача не найдена.")
        if employee is None:
            raise ValueError("Сотрудник не найден.")
        existing = self.db.scalar(select(BookReturn).where(BookReturn.loan_id == loan_id))
        if existing:
            raise ValueError("Для этой выдачи возврат уже зарегистрирован.")
        copy = self.repo.get_copy(loan.copy_id)
        copy.status = "available"
        returned = BookReturn(loan_id=loan_id, employee_id=employee_id,
                              return_date=datetime.utcnow(), condition=condition)
        self.db.add(returned)
        self.db.commit()
        self.db.refresh(returned)
        return returned
