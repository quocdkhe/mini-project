from pydantic import BaseModel
from datetime import time

class SlotSchema(BaseModel):
    schedule_id: int
    time_start: time
    time_end: time
    price: int

class TimeSlot(BaseModel):
    time_start: time
    time_end: time
    price: int