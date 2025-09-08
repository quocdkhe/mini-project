from fastapi import APIRouter, Depends, File, UploadFile
from schemas.appointments import AppointmentUpdate, AppointmentCreate, parse_appointment_form
from typing import Optional
from models.appointments import Appointments
from utils.security import role_required
from utils.file_upload import upload_file_to_s3

router = APIRouter()

@router.patch("/appointments/{id}")
def update_appointment_status(
    id: int,
    payload: AppointmentUpdate = Depends(parse_appointment_form), 
    mr_file: Optional[UploadFile] = File(None), 
    user=Depends(role_required("doctor", "patient"))):
    mr_url = upload_file_to_s3(mr_file, "medical_record") if mr_file else None
    Appointments.update_status(payload, mr_url ,id)

@router.get("/appointments/{id}")
def get_medical_record_file(id: int):
    return Appointments.get_medical_record_file(id)

@router.get("/appointments/")
def get_all_appointments(user=Depends(role_required("patient"))):
    return Appointments.get_all_patient_appointments(user["id"])

@router.post("/appointments/")
def make_a_new_appointment(payload:AppointmentCreate, user=Depends(role_required("patient"))):
    Appointments.create_new(payload, user["id"])