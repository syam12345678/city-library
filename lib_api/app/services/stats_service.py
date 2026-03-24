from datetime import date
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.models.loan import Loan


async def get_member_stats( member_id: int,db: AsyncSession):
    result = await db.execute(select(Loan).where(Loan.member_id == member_id))

    loans = result.scalars().all()
    if not loans:
        raise HTTPException(status_code=400,detail="Loan does not exist by this ID")

    active_loans = 0
    overdue_count = 0
    fine_owed = 0
    books_read = 0

    today = date.today()

    for loan in loans:

        if loan.status == "active":

            active_loans += 1

        elif loan.status == "overdue":

            overdue_count += 1

            overdue_days = max(0, (today - loan.due_date).days)

            fine_owed += (
                overdue_days
                * loan.fine_per_day
            )

        elif loan.status == "returned":

            books_read += 1

    return {
        "active_loans": active_loans,
        "overdue_count": overdue_count,
        "fine_owed": fine_owed,
        "books_read": books_read
    }


async def get_lib_stats( db: AsyncSession):

    result = await db.execute(select(Loan).where(Loan.status == "overdue" ))

    loans = result.scalars().all()
    if not loans:
        raise HTTPException(status_code=400,detail="No Overdue Loans ")
    overdue_loans = len(loans)


    total_fines_amount = 0
    max_days_overdue = 0

    today = date.today()

    for loan in loans:

        days_overdue = max(0,(today - loan.due_date).days )

        fine = (days_overdue* loan.fine_per_day)

        total_fines_amount += fine

        if days_overdue > max_days_overdue:

            max_days_overdue = days_overdue

    return {
        "overdue_loans": overdue_loans,
        "total_fines_amount": total_fines_amount,
        "max_days_overdue": max_days_overdue
    }