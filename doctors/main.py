from urllib import response
from fastapi import FastAPI
from datetime import date
from pydantic import BaseModel, field_validator
from typing import List, Optional, Literal
import re
from fastapi import HTTPException,Depends
from Routers.patient_model import router as patient_model_router    
from Exceptions import PatientNotFoundException
from fastapi.responses import JSONResponse
from databases.database import get_db
from sqlalchemy.orm import Session


app = FastAPI(title="HiDoctor Training API", version="1.0.0")
app.include_router(patient_model_router)
@app.get("/test-db") #to check database connection
def test_db(db: Session = Depends(get_db)):
    return {"message": "Database connection successful"}

@app.exception_handler(PatientNotFoundException)
def patient_not_found_exception_handler(request, id: Exception):
    return JSONResponse(
        status_code=404,
        content={"detail": f"Patient with ID {id} not found"}
    )
DOCTORS: List[dict] =  [
 {"doctor_code":"DR10001","doctor_name":"Ramesh Kumar","region":"Chennai","category":"A"},
 {"doctor_code":"DR10002","doctor_name":"Suresh Rao","region":"Hyderabad","category":"B"},
 {"doctor_code":"DR10003","doctor_name":"Anita Sharma","region":"Bangalore","category":"A"},
 {"doctor_code":"DR10004","doctor_name":"Vikram Singh","region":"Delhi","category":"C"},
 {"doctor_code":"DR10005","doctor_name":"Meena Reddy","region":"Chennai","category":"B"},
 {"doctor_code":"DR10006","doctor_name":"Arjun Patel","region":"Mumbai","category":"A"},
 {"doctor_code":"DR10007","doctor_name":"Kiran Nair","region":"Kochi","category":"C"},
 {"doctor_code":"DR10008","doctor_name":"Rahul Verma","region":"Pune","category":"B"},
 {"doctor_code":"DR10009","doctor_name":"Sneha Iyer","region":"Chennai","category":"A"},
 {"doctor_code":"DR10010","doctor_name":"Deepak Gupta","region":"Delhi","category":"C"},
 {"doctor_code":"DR10011","doctor_name":"Priya Menon","region":"Trivandrum","category":"A"},
 {"doctor_code":"DR10012","doctor_name":"Nikhil Joshi","region":"Hyderabad","category":"B"},
 {"doctor_code":"DR10013","doctor_name":"Lakshmi Devi","region":"Chennai","category":"C"},
 {"doctor_code":"DR10014","doctor_name":"Rohit Agarwal","region":"Kolkata","category":"A"},
 {"doctor_code":"DR10015","doctor_name":"Neha Kapoor","region":"Delhi","category":"B"},
 {"doctor_code":"DR10016","doctor_name":"Sanjay Mishra","region":"Lucknow","category":"C"},
 {"doctor_code":"DR10017","doctor_name":"Anil Desai","region":"Ahmedabad","category":"A"},
 {"doctor_code":"DR10018","doctor_name":"Pooja Bhat","region":"Bangalore","category":"B"},
 {"doctor_code":"DR10019","doctor_name":"Manoj Tiwari","region":"Patna","category":"C"},
 {"doctor_code":"DR10020","doctor_name":"Kavita Das","region":"Kolkata","category":"A"}
]

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "HiDoctor Training API"}

@app.get("/version")
def version():
    return {"version": "1.0.0", "today": date.today().isoformat()}

@app.get("/domain-info")
def domain_info():
    return {
        "MR": "Medical Representative who visits doctors",
        "DCR": "Daily Call Report recording doctor visits",
        "POB": "Prescription On Board estimate"
    }

@app.get("/doctors_list")
def full_list(region : Optional[str]= None,category: Optional[Literal["A","B","C"]]= "A",name : Optional[str]=None,doctor_code: Optional[str] = None):
    results = DOCTORS
    if not DOCTORS:
        raise HTTPException(status_code=404, detail="No doctors found")
    if region:
        results = [doc for doc in results if doc["region"].upper()== region.upper()]
    if category:
        results = [doc for doc in results if doc["category"].upper() == category.upper()]    
    if name:
        results = [doc for doc in results if name.lower() == doc["doctor_name"].lower()]
    if doctor_code:
        results = [doc for doc in results if doctor_code.upper() == doc["doctor_code"].upper()]
    if not results:
        raise HTTPException(status_code=404, detail="No doctors found matching the criteria")
    return results




class DoctorCreate(BaseModel):
    doctor_code: str
    doctor_name: str
    region: str
    category: Literal["A","B","C"]

    @field_validator("doctor_code")
    @classmethod
    def validate_code(cls, v):
        if not re.fullmatch(r"DR[0-9]{5}", v):
            raise ValueError("Invalid doctor code")
        return v
    @field_validator("doctor_name")
    @classmethod
    def validate_name(cls,v):
        if (len(v.strip()) < 3):
            raise ValueError("Doctor name must be at least 3 characters long")
        return v.strip()
    @field_validator("region")
    @classmethod
    def validate_region(clss,v):
        if len(v.strip()) < 3:
            raise ValueError("Region cannot be empty")
        return v.strip()



@app.post("/doctors")
def create_doctor(doctor: DoctorCreate):
    DOCTORS.append(doctor.model_dump())
    return doctor

@app.put("/doctors/{doctor_code}")
def update_doctor(doctor_code: str, doctor: DoctorCreate):
    for idx, doc in enumerate(DOCTORS):
        if doc["doctor_code"].upper() == doctor_code.upper():
            DOCTORS[idx] = doctor.model_dump()
            return doctor
    raise HTTPException(status_code=404, detail="Doctor not found")

@app.delete("/doctors/{doctor_code}")
def delete_doctor(doctor_code: str):
    for idx, doc in enumerate(DOCTORS):
        if doc["doctor_code"].upper() == doctor_code.upper():
            del DOCTORS[idx]
            return {"detail": "Doctor deleted"}
    raise HTTPException(status_code=404, detail="Doctor not found")

class response_model_schema(BaseModel):
    doctor_code: str
    doctor_name: str

@app.get("/doctors_response_model", response_model = response_model_schema)
def doctors_response_model_format(doctor_code : str):
    for doc in DOCTORS:
        if doc["doctor_code"].upper() == doctor_code.upper():
            return doc
    raise HTTPException(status_code=404, detail="Doctor not found")