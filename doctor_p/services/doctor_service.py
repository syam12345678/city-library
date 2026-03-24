from fastapi import HTTPException
from schemas.doctor_schema import Doctorcreate,DoctorResponse

async def get_all_doctors(conn):
    rows = await conn.fetch(
        "SELECT * FROM doctors ORDER BY doctor_code ASC"
    )
    return [dict(r) for r in rows]


async def get_doctor_by_code(conn, doctor_code: str):
    row = await conn.fetchrow(
        "SELECT * FROM doctors WHERE doctor_code = $1",
        doctor_code
    )
    return dict(row) if row else None

async def create_doctor(doctor: Doctorcreate, conn):
    # Check if doctor with same code already exists
    existing = await get_doctor_by_code(conn, doctor.doctor_code)
    if existing:
        raise HTTPException(status_code=400, detail="Doctor code already exists")

    # Insert new doctor
    await conn.execute(
        """
        INSERT INTO doctors (doctor_code, doctor_name, speciality, region, category, is_active)
        VALUES ($1, $2, $3, $4, $5, $6)
        """,
        doctor.doctor_code,
        doctor.doctor_name,
        doctor.speciality,
        doctor.region,
        doctor.category,
        doctor.is_active
    )

    return await get_doctor_by_code(conn, doctor.doctor_code)
async def update_doctor(doctor_code: str, doctor: Doctorcreate, conn):
    # Check if doctor exists
    existing = await get_doctor_by_code(conn, doctor_code)
    if not existing:
        raise HTTPException(status_code=404, detail="Doctor not found")

    # Update doctor details
    await conn.execute(
        """
        UPDATE doctors
        SET doctor_name = $1, speciality = $2, region = $3, category = $4, is_active = $5
        WHERE doctor_code = $6
        """,
        doctor.doctor_name,
        doctor.speciality,
        doctor.region,
        doctor.category,
        doctor.is_active,
        doctor_code
    )

    return await get_doctor_by_code(conn, doctor_code)

async def delete_doctor(doctor_code: str, conn):
    # Check if doctor exists
    existing = await get_doctor_by_code(conn, doctor_code)
    if not existing:
        raise HTTPException(status_code=404, detail="Doctor not found")

    # Delete doctor
    await conn.execute(
        "DELETE FROM doctors WHERE doctor_code = $1",
        doctor_code
    )
    return {"message": "Doctor deleted successfully"}


