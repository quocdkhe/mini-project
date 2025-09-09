from utils.security import role_required
from fastapi import APIRouter, Depends
from schemas.patients import PatientSchema, PatientRegister
from schemas.users import UserSchema
from models.patients import Patients

router = APIRouter()


@router.post("/register/", response_model=int)
def register_as_a_new_patient(patient: PatientRegister):
    return Patients.create_patient(patient)

@router.get("/patients/{id}")
def get_patient_detail_by_id(id: int):
    return Patients.get_details_by_id(id)

@router.get("/patients/me/")
def get_current_current_account(user=Depends(role_required("patient"))):
    patient_id = Patients.get_id_by_user_id(user["id"])
    return Patients.get_details_by_id(patient_id)

@router.put("/patients/me")
def update_patient_account(patient: PatientSchema ,user=Depends(role_required("patient"))):
    Patients.update_patient_detail(user["id"], patient)