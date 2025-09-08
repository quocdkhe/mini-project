from fastapi import APIRouter, Depends, File, UploadFile
from typing import Optional
from schemas.specifications import parse_specification_form
from schemas.specifications import SpecificationSchema
from models.specifications import Specifications
from utils.file_upload import upload_file_to_s3
router = APIRouter()

@router.post("/specifications/", response_model=int)
def add_a_new_specification(payload: SpecificationSchema = Depends(parse_specification_form), image: Optional[UploadFile] = File(None)):
    image_url = upload_file_to_s3(image, "images") if image else None
    return Specifications.create_new(payload, image_url)

@router.get("/specifications/{id}")
def get_specification_detail(id: int):
    return Specifications.get_details(id)

@router.get("/specifications/")
def get_specification_list():
    return Specifications.get_list()

@router.put("/specifications/{id}")
def update_specification_detail(id: int, spec: SpecificationSchema = Depends(parse_specification_form), image: Optional[UploadFile] = File(None)):
    image_url = upload_file_to_s3(image, "images") if image else None
    Specifications.update_spec_info(spec, id, image_url)




