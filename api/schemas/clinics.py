from fastapi import Form
from pydantic import BaseModel, Field

class ClinicSchema(BaseModel):
    name: str = Field(max_length=50)
    address: str = Field(max_length=200)
    city: str = Field(max_length=50)
    description: str

def parse_clinic_form(
    name: str = Form(...),
    address: str = Form(...),
    city: str = Form(...),
    description: str = Form(...)
) -> ClinicSchema:
    return ClinicSchema(name=name, address=address, city=city, description=description)