from sqlalchemy.orm import Session
from models.patient import Patient
from schemas.patient import Patient_req
import Exceptions

def list_all_patients(db : Session):
    return db.query(Patient).all()

def get_patient_by_id(id: int, db: Session):
    patient = db.query(Patient).filter(Patient.id == id).first()
    
    if patient is None:
        raise Exceptions.PatientNotFoundException(id=id)
    
    return patient

def create_patient(patient: Patient_req, db: Session):
    obj =  Patient(**patient.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"message": "Patient created successfully", "patient": obj}

def update_patient(id: int, patient: Patient_req, db: Session):
    existing_patient = db.query(Patient).filter(Patient.id == id).first()
    
    if existing_patient is None:
        raise Exceptions.PatientNotFoundException(id=id)
    
    existing_patient.name = patient.name
    existing_patient.age = patient.age
    db.commit()
    db.refresh(existing_patient)
    
    return {"message": "Patient updated successfully", "patient": existing_patient}
def delete_patient(id: int, db: Session):
    patient = db.query(Patient).filter(Patient.id == id).first()
    
    if patient is None:
        raise Exceptions.PatientNotFoundException(id=id)
    
    db.delete(patient)
    db.commit()
    
    return {"message": "Patient deleted successfully"}
