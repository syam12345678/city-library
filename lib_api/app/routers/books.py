from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.book import Book
from app.models.loan import Loan
from app.schemas.book import BookCreate, BookRead, BookUpdate
from app.services.book_service import get_books, get_book_by_id, create_book, update_book,delete_book  
from typing import Optional, List


router = APIRouter()

@router.get("/books", response_model=list[BookRead])
async def get_all_books(db: AsyncSession = Depends(get_db),genre : Optional[str] = None, author: Optional[str] = None, title: Optional[str] = None):
    return await get_books(db, genre, author, title)


@router.get("/books/{book_id}", response_model=BookRead)
async def get_by_id(book_id: int, db: AsyncSession = Depends(get_db)):
    result= await get_book_by_id(db, book_id)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    return result

@router.post("/books", response_model=BookRead, status_code=201)
async def createbook(book: BookCreate, db: AsyncSession = Depends(get_db)):
    return await create_book(book, db)

@router.put("/books/{book_id}",response_model=BookRead)
async def update_books(book_id: int, book_update: BookUpdate, db: AsyncSession = Depends(get_db)):
    return await update_book(book_id, book_update, db)

@router.delete("/books/{book_id}")
async def delete_B(book_id : int,db:AsyncSession = Depends(get_db)):
    return await delete_book(book_id,db)