from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.services.stats_service import get_member_stats,get_lib_stats

router = APIRouter()


@router.get("/stats/member/{member_id}")
async def member_stats(member_id: int, db: AsyncSession = Depends(get_db)):
    return await get_member_stats(member_id,db)


@router.get("/stats/librarian")
async def librarian_stats(db: AsyncSession = Depends(get_db)):
    return await get_lib_stats(db)