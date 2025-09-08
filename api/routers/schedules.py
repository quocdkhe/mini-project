from fastapi import APIRouter, Depends
from schemas.schedules import ScheduleCreate
from models.schedules import Schedules
from utils.security import role_required
router = APIRouter()

@router.post("/schedules")
def create_a_new_schedule(schedule: ScheduleCreate, user=Depends(role_required("doctor"))):
    Schedules.create_new(schedule, user["id"])

@router.get("/schedules/")
def get_list_of_slots_by_day(date, user=Depends(role_required("doctor"))):
    return Schedules.get_schedule_by_day(date, user["id"])