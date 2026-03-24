from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from databases.database import get_db
from models.patient import Patient
from schemas.patient import Patient_req, patient_res
from services.patient_service import list_all_patients, get_patient_by_id, create_patient, update_patient, delete_patient


router = APIRouter(prefix="/patients", tags=["Patients"])


# 🔹 GET all patients
@router.get("/", response_model=list[patient_res])
def list_patients(db: Session = Depends(get_db)):
    return list_all_patients(db)


# 🔹 GET patient by ID
@router.get("/{id}", response_model=patient_res)
def get_patient(id: int, db: Session = Depends(get_db)):
    return get_patient_by_id(id, db)  
@router.post("/", response_model=patient_res)
def create_patient(patient: Patient_req, db: Session = Depends(get_db)):
    return create_patient(patient, db)

@router.put("/{id}", response_model=patient_res)
def update_patient(id: int, patient: Patient_req, db: Session = Depends(get_db)):
    return update_patient(id, patient, db)
     
@router.delete("/{id}", response_model=patient_res)
def delete_patient(id: int, db: Session = Depends(get_db)):
    return delete_patient(id, db)
    