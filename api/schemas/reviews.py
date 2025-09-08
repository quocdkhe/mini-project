from pydantic import BaseModel

class ReviewCreate(BaseModel):
    appointment_id: int
    doctor_id:int
    comment: str
