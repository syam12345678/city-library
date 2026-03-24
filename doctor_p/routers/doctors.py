from fastapi import APIRouter, Depends, HTTPException
from asyncpg import Connection
from schemas.doctor_schema import Doctorcreate, DoctorResponse
from typing import List
from db import get_db
from services.doctor_service import get_all_doctors, get_doctor_by_code, create_doctor, update_doctor, delete_doctor

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.get("/", response_model=List[DoctorResponse])
async def list_doctors(conn: Connection = Depends(get_db)):
    return await get_all_doctors(conn)


@router.get("/{doctor_code}", response_model=DoctorResponse)
async def get_doctor(doctor_code: str, conn: Connection = Depends(get_db)):
    doctor = await get_doctor_by_code(conn, doctor_code)

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor

@router.post("/", response_model=DoctorResponse)
async def created_doctor(doctor: Doctorcreate, conn: Connection = Depends(get_db)):
    return await create_doctor(doctor, conn)
@router.put("/{doctor_code}", response_model=DoctorResponse)
async def updated_doctor(doctor_code: str, doctor: Doctorcreate, conn: Connection = Depends(get_db)):
    return await update_doctor(doctor_code, doctor, conn)
@router.delete("/{doctor_code}", response_model=dict)
async def deleted_doctor(doctor_code: str, conn: Connection = Depends(get_db)):
    return await delete_doctor(doctor_code, conn)


