from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

class Patient_req(BaseModel):
    id : int 
    name : str
    age : int

class patient_res(BaseModel):
    name : str
    age : int