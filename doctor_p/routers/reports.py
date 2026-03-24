from fastapi import APIRouter, Depends, Query
from asyncpg import Connection

from db import get_db
from services.report_service import get_summary, get_monthly_achievement, get_all_reports

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/summary")
async def summary(conn: Connection = Depends(get_db)):
    return await get_summary(conn)


@router.get("/monthly-achievement")
async def monthly_achievement(
    year: int = Query(...),
    month: int = Query(..., ge=1, le=12),
    conn: Connection = Depends(get_db)
):
    return await get_monthly_achievement(conn, year, month)
@router.get("/all")
async def all_report(conn: Connection = Depends(get_db)):
    return await get_all_reports(conn)