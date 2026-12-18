from fastapi import FastAPI
from app.models.entities import Base, Employee, Genre, Publisher, Author, Book, BookCopy
from app.dal.database import engine, SessionLocal
from app.api.routes import router

app = FastAPI(title="Library Management API", version="1.0.0",
              description="Учебная информационная система управления библиотекой")
Base.metadata.create_all(bind=engine)
app.include_router(router)

def seed_demo_data():
    db = SessionLocal()
    try:
        if db.query(Employee).count() == 0:
            db.add(Employee(full_name="Петров Петр Петрович", position="Библиотекарь"))
        if db.query(Genre).count() == 0:
            genre = Genre(name="Фантастика")
            publisher = Publisher(name="Учебное издательство", city="Москва")
            author = Author(full_name="Иванов Иван Иванович")
            db.add_all([genre, publisher, author])
            db.flush()
            book = Book(title="Основы программирования", isbn="978-5-00000-000-1",
                        publication_year=2025, genre_id=genre.genre_id,
                        publisher_id=publisher.publisher_id)
            db.add(book)
            db.flush()
            db.add(BookCopy(book_id=book.book_id, inventory_number="INV-0001", status="available"))
        db.commit()
    finally:
        db.close()

seed_demo_data()
