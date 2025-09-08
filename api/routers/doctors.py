from fastapi import APIRouter, Depends, File, UploadFile
from typing import Optional
from schemas.doctors import DoctorSchema, DoctorUpdate, parse_doctor_update
from models.doctors import Doctors
from utils.security import role_required
from utils.file_upload import upload_file_to_s3
router = APIRouter()

@router.post("/doctors/", response_model=int)
def create_a_new_doctor_account(doctor: DoctorSchema, user=Depends(role_required("admin"))):
    return Doctors.create_new(doctor)

@router.put("/doctors/me")
def update_current_doctor_account(
    payload: DoctorUpdate = Depends(parse_doctor_update),
    avatar: Optional[UploadFile] = File(None),
    user=Depends(role_required("doctor"))):
    avatar_url = upload_file_to_s3(avatar, "avatars") if avatar else None
    return Doctors.update_info(payload, user["id"], avatar_url)

@router.get("/doctors/me")
def get_current_doctor_account(user=Depends(role_required("doctor"))):
    return Doctors.get_details(user["id"])

@router.get("/doctors/")
def get_list_of_doctors(city: str = "", specification_id: int = 0, clinic_id: int = 0):
    return Doctors.get_list_of_doctors(city, specification_id, clinic_id)

@router.get("/doctors/{id}")
def get_doctor_details_by_id(doctor_id: int):
    return Doctors.show_all_information(doctor_id)

@router.get("/doctors/top/")
def get_top_doctor_by_bookings():
    return Doctors.get_top_doctors();