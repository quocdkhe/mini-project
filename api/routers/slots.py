from fastapi import APIRouter, Depends
from utils.security import role_required
from models.slots import Slots
from models.schedules import Schedules

router = APIRouter()

@router.delete("/slots/{id}")
def delete_slot_by_id(id: int, user=Depends(role_required("doctor"))):
    Slots.delete_slot_by_id(id)

@router.get("/slots/{id}")
def get_slot_detail_by_id(id: int):
    return Slots.get_slot_detail_by_id(id)

@router.get("/slots")
def get_slots_by_day_and_doctor_id(doctor_id: int, date):
    schedule_id = Schedules.get_by_doctor_id_and_date(date, doctor_id)
    return Slots.get_all_slots_by_schedule_id(schedule_id)





