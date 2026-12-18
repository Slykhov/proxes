from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Reader(Base):
    __tablename__ = "readers"
    reader_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(150))
    phone: Mapped[str | None] = mapped_column(String(30), nullable=True)
    email: Mapped[str | None] = mapped_column(String(120), nullable=True)

class Employee(Base):
    __tablename__ = "employees"
    employee_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(150))
    position: Mapped[str] = mapped_column(String(80))

class Genre(Base):
    __tablename__ = "genres"
    genre_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)

class Publisher(Base):
    __tablename__ = "publishers"
    publisher_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150))
    city: Mapped[str | None] = mapped_column(String(100), nullable=True)

class Book(Base):
    __tablename__ = "books"
    book_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    isbn: Mapped[str] = mapped_column(String(20), unique=True)
    publication_year: Mapped[int] = mapped_column(Integer)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.genre_id"))
    publisher_id: Mapped[int] = mapped_column(ForeignKey("publishers.publisher_id"))

class Author(Base):
    __tablename__ = "authors"
    author_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(150))

class BookAuthor(Base):
    __tablename__ = "book_authors"
    __table_args__ = (UniqueConstraint("book_id", "author_id"),)
    book_author_id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.book_id"))
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.author_id"))

class BookCopy(Base):
    __tablename__ = "book_copies"
    copy_id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.book_id"))
    inventory_number: Mapped[str] = mapped_column(String(30), unique=True)
    status: Mapped[str] = mapped_column(String(20), default="available")

class Loan(Base):
    __tablename__ = "loans"
    loan_id: Mapped[int] = mapped_column(primary_key=True)
    reader_id: Mapped[int] = mapped_column(ForeignKey("readers.reader_id"))
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.employee_id"))
    copy_id: Mapped[int] = mapped_column(ForeignKey("book_copies.copy_id"))
    loan_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    due_date: Mapped[datetime] = mapped_column(DateTime)

class BookReturn(Base):
    __tablename__ = "returns"
    return_id: Mapped[int] = mapped_column(primary_key=True)
    loan_id: Mapped[int] = mapped_column(ForeignKey("loans.loan_id"), unique=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.employee_id"))
    return_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    condition: Mapped[str] = mapped_column(String(50), default="good")
