from pydantic import BaseModel
from datetime import date
from schemas.slots import TimeSlot

class ScheduleSchema(BaseModel):
    doctor_id: int
    date: date

class ScheduleCreate(BaseModel):
    date: date
    slots: list[TimeSlot]


