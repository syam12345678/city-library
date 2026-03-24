from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional, List
from app.database import get_db
from app.models.member import Member
from app.schemas.member import MemberCreate, MemberRead
from app.services.member_service import get_members,get_member_by_id,create_member

router = APIRouter()

@router.get("/members", response_model=list[MemberRead])
async def read_members(db: AsyncSession = Depends(get_db)):
    return await get_members(db)
    
@router.get("/members/{member_id}", response_model=MemberRead)
async def read_member_byid(member_id: int, db: AsyncSession = Depends(get_db)):
    return await get_member_by_id(db, member_id)

@router.post("/members", response_model=MemberRead)
async def createe_member(member : MemberCreate, db: AsyncSession = Depends(get_db)):
    return await create_member(db,member)

  

