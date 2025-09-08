from pydantic import BaseModel, Field
from fastapi import Form
from .users import UserSchema, UserUpdate

class DoctorSchema(BaseModel):
    user: UserSchema
    specification_id: int
    clinic_id: int
    image: str = Field(max_length=255)
    short_desc: str
    long_desc: str

class DoctorUpdate(BaseModel):
    user: UserUpdate
    specification_id: int
    clinic_id: int
    short_desc: str
    long_desc: str

def parse_doctor_update(
    name: str = Form(...),
    phone: str = Form(...),
    email: str = Form(...),
    specification_id: int = Form(...),
    clinic_id: int = Form(...),
    short_desc: str = Form(...),
    long_desc: str = Form(...),
) -> DoctorUpdate:

    return DoctorUpdate(
        user=UserUpdate(name=name, phone=phone, email=email),
        specification_id=specification_id,
        clinic_id=clinic_id,
        short_desc=short_desc,
        long_desc=long_desc,
    )


