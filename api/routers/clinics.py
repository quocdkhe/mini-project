from fastapi import APIRouter, Depends, File, UploadFile
from typing import Optional
from schemas.clinics import ClinicSchema, parse_clinic_form
from models.clinics import Clinics
from utils.file_upload import upload_file_to_s3
router = APIRouter()

@router.post("/clinics/", response_model=int)
def add_a_new_clinic(payload: ClinicSchema = Depends(parse_clinic_form), image: Optional[UploadFile] = File(None)):
    image_url = upload_file_to_s3(image, "images") if image else None
    return Clinics.create_a_new_clinic(payload, image_url)

@router.get("/clinics")
def get_list_of_clinics(city: str = ""):
    return Clinics.get_list_of_clinic(city)

@router.get("/clinics/{id}")
def get_clinic_detail_by_id(id: int):
    return Clinics.get_clinic_details_by_id(id)

@router.put("/clinics/{id}")
def update_clinic_information(id: int, payload: ClinicSchema = Depends(parse_clinic_form), image: Optional[UploadFile] = File(None)):
    image_url = upload_file_to_s3(image, "images") if image else None
    return Clinics.update_clinic_information(payload, id, image_url)
