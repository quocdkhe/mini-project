from pydantic import BaseModel
from fastapi import Form
from typing import Literal

class AppointmentUpdate(BaseModel):
    status: Literal["pending", "completed", "cancelled"]

def parse_appointment_form(
    status: str = Form(...)
) -> AppointmentUpdate:
    return AppointmentUpdate(status = status)

class AppointmentCreate(BaseModel):
    slot_id: int
    reason_for_visiting: str