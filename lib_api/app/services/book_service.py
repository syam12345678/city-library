from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.models.book import Book
from app.models.loan import Loan
from app.schemas.book import BookCreate, BookUpdate, BookRead
from fastapi import HTTPException   
from typing import Optional, List


async def get_books(db :AsyncSession, genre: Optional[str] = None, author: Optional[str] = None, title: Optional[str] = None):
    query = select(Book)
    if genre:
        query = query.where(Book.genre == genre)
    if author:
        query = query.where(Book.author.ilike(f"%{author}%"))
    if title:
        query = query.where(Book.title.ilike(f"%{title}%"))
    result = await db.execute(query)
    final_result = result.scalars().all()
    if not final_result:
        raise HTTPException(status_code=404, detail="No books found matching the criteria")
    return final_result


async def get_book_by_id(db: AsyncSession, book_id: int):
    result = await db.execute(select(Book).where(Book.id == book_id))
    final_result = result.scalar_one_or_none()
    if not final_result:
        raise HTTPException(status_code=404, detail="Book not found")
    return final_result

async def create_book(book: BookCreate,db: AsyncSession):
    existed_book = await db.execute(select(Book).where(Book.isbn == book.isbn).where(Book.title == book.title).where(Book.author == book.author))
    if existed_book.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Book with the same ISBN, title, and author already exists")
    new_book = Book(**book.model_dump(), available_copies=book.total_copies)
    db.add(new_book)
    await db.commit()
    await db.refresh(new_book)
    return new_book

async def update_book(book_id: int, book_update: BookUpdate, db: AsyncSession):
    results = await get_book_by_id(db, book_id)
    book = results
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    book.title = book_update.title 
    book.author = book_update.author
    book.genre = book_update.genre
    book.isbn = book_update.isbn
    book.total_copies = book_update.total_copies
    await db.commit()
    await db.refresh(book)
    return book
async def delete_book(book_id :int ,db:AsyncSession):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book_exist = result.scalar_one_or_none()
    if not book_exist:
        raise HTTPException(status_code=400,detail="Book not exist by this ID")
    
    result1 = await db.execute(select(Loan).where(book_id == Loan.book_id,Loan.status.in_(["active","overdue"])))
    loan_exist = result1.scalar_one_or_none()
    if loan_exist:
        raise HTTPException(status_code=404,detail="The Book have loan ,cannot perform Delete operation")
    
    await db.delete(book_exist)
    await db.commit()
    return{"message":"The Book deleted succesfully"}