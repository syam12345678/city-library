from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.loan import Loan
from app.schemas.loan import LoanCreate, LoanRead, LoanReadWithDetails
from app.services.loan_service import get_loans_all,get_loan_id,create_new_loan,return_book,refresh_all_loans
from typing import Optional

router = APIRouter()


@router.get("/loans",response_model =list[LoanRead])
async def get_loans(db : AsyncSession = Depends(get_db),member_id:Optional[int] = None ,status:Optional[str] = None):
    return await get_loans_all(db,member_id,status)

@router.get("/loans/{id}", response_model=LoanReadWithDetails)
async def get_loan_by_ids(id :int,db: AsyncSession = Depends(get_db)):
    return await get_loan_id(id,db)

@router.post("/loans",response_model = LoanRead)
async def create_loan(new_loan : LoanCreate,db : AsyncSession=Depends(get_db)):
    return await create_new_loan(new_loan,db)

@router.patch("/loans/{id}/return",response_model=LoanRead)
async def return_loan(id : int ,db : AsyncSession=Depends(get_db)):
    return await return_book(id,db)

@router.post("/loans/refresh-statuses")
async def refresh_loans(db:AsyncSession=Depends(get_db)):
    return await refresh_all_loans(db)