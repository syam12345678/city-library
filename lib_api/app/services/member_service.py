from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.member import Member
from app.schemas.member import MemberCreate
from fastapi import HTTPException
async def get_members(db: AsyncSession):
    result = await db.execute(select(Member))
    members = result.scalars().all()    
    return members

async def get_member_by_id(db: AsyncSession, member_id: int):
    result = await db.execute(select(Member).where(Member.id == member_id))
    member = result.scalar_one_or_none()
    if member is None:
        raise HTTPException(status_code=404, detail = "Member not found")
    return member

async def create_member(db: AsyncSession, member: MemberCreate):
    exist_mem = await db.execute(select(Member).where(Member.email == member.email))
    exist_mem = exist_mem.scalar_one_or_none()
    if exist_mem:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_member = Member(**member.model_dump())
    db.add(new_member)
    await db.commit()
    await db.refresh(new_member)
    return new_member 