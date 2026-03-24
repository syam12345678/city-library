from pydantic import BaseModel

class Doctorcreate(BaseModel):
    doctor_code: str
    doctor_name: str
    speciality: str
    region: str
    category: str
    is_active: bool
class DoctorResponse(BaseModel):  
        doctor_code: str
        doctor_name: str
        speciality: str
        region: str
        category: str
        is_active: bool
