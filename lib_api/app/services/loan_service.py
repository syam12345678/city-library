from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from datetime import date, timedelta
from fastapi import HTTPException
from typing import Optional
from app.models.loan import Loan
from app.models.book import Book
from app.models.member import Member
from app.schemas.loan import LoanCreate,LoanRead,LoanReadWithDetails
from datetime import date,timedelta
from sqlalchemy.orm import selectinload


async def get_loans_all(db : AsyncSession,member_id : Optional[int]=None,status : Optional[str]=None):
    query = select(Loan)
    if member_id :
        query = query.where(Loan.member_id == member_id)
    if status:
        query = query.where(Loan.status == status)
    
    result = await db.execute(query)
    final_result = result.scalars().all()
    if not final_result:
        raise HTTPException(status_code=400 ,detail="No results found ")
    return final_result

async def get_loan_id(loan_id : int,db : AsyncSession):
    existed = await db.execute(select(Loan).options(selectinload(Loan.book),selectinload(Loan.member)).where(Loan.id == loan_id))
    result = existed.scalar_one_or_none()
    if not result:
        raise HTTPException(status_code=404 ,detail= "No Loan found by this ID")
    return result

async def create_new_loan(new_loan : LoanCreate,db : AsyncSession):
    result = await db.execute(select(Book).where(Book.id == new_loan.book_id))
    book_exist = result.scalar_one_or_none()
    if not book_exist:
        raise HTTPException(status_code=404 ,detail="book not found")
    if book_exist.available_copies <= 0:
        raise HTTPException(status_code=400,detail="Copies are not available")
    
    member_exist = await db.execute(select(Member).where(Member.id == new_loan.member_id))
    if not member_exist.scalar_one_or_none():
        raise HTTPException(status_code=404,detail="Member not existed")
    
    existed_loan= await db.execute(select(Loan).where(Loan.book_id == new_loan.book_id,Loan.member_id == new_loan.member_id,Loan.status.in_(["active","overdue"])))

    result= existed_loan.scalar_one_or_none()
    if result:
        raise HTTPException(status_code = 409,detail="Loan already Exist No duplicates allowed")
    

    new_loan = Loan(
        book_id=new_loan.book_id,
        member_id=new_loan.member_id,
        due_date=date.today()+timedelta(days=14),
        status="active",
        fine_per_day=5
    )

    book_exist.available_copies -= 1

    assert book_exist.available_copies >= 0

    db.add(new_loan)
    await db.commit()
    await db.refresh(new_loan)
    return new_loan
    


async def return_book(id : int ,db : AsyncSession):
    result = await db.execute(select(Loan).where(Loan.id == id))
    loan_exist= result.scalar_one_or_none()

    if not loan_exist:
        raise HTTPException(status_code=404,detail="Loan with this ID does not exist")
    
    result3 = await db.execute(select(Book).where(Book.id == loan_exist.book_id))
    Book_exist = result3.scalar_one_or_none()
    
    if loan_exist.status == "returned":
        raise HTTPException(status_code=400 ,detail="The Book is already returned")
    

    loan_exist.returned_date = date.today()
    loan_exist.status = "returned"


    Book_exist.available_copies += 1

    assert Book_exist.available_copies <= Book_exist.total_copies

    await db.commit()
    await db.refresh(loan_exist)
    return loan_exist

async def refresh_all_loans(db:AsyncSession):
    result = await db.execute(select(Loan).where(Loan.status != "returned"))
    loans = result.scalars().all()
    count =0
    for i in loans:
        if date.today() > i.due_date:

            if i.status != "overdue":
               
               i.status = "overdue"
               count +=1
        else :
            if i.status != "active":
               i.status = "active"
               count +=1
    
    return {f"updated loans:{count}"}  


    
    