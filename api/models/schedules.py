import peewee as p
from .base import MyBaseModel
from schemas.schedules import ScheduleCreate
from models.slots import Slots
from utils.helpers import check_time_overlap
from models.doctors import Doctors

class Schedules(MyBaseModel):
    date = p.DateField(null=False)
    doctor_id = p.IntegerField(null=False)

    @classmethod
    def get_by_doctor_id_and_date(cls, date, doctor_id: int):
        """
            Get schedule id by doctor_id and date,
            usually use when to check that: this doctor already has schedule on this day, or not
        """
        schedule = cls.select(cls.id).where((cls.date == date) & (cls.doctor_id == doctor_id)).first()
        if schedule:
            return schedule.id
        else:
            return 0

    @classmethod
    def create_new(cls, schedule: ScheduleCreate, user_id: int):
        """
            This function will create a new schedule
            How to: Check doctor create schedule on that date or not, if yes, merge old slot with new slot
            Check for time overlap
        """
        #Get doctor_id by user_id
        doctor_id = Doctors.get_id_by_user_id(user_id)
        # TODO: Need to validate the doctor created schedules on that date or not
        current_schedule_id = cls.get_by_doctor_id_and_date(schedule.date, doctor_id)
        if current_schedule_id: # already have schedule on that date
            #get all old slots
            current_slots = Slots.select(Slots.time_start, Slots.time_end).where(Slots.schedule_id == current_schedule_id)
            #merge 2 array of time slot
            slots = []
            slots.extend(schedule.slots)
            slots.extend(current_slots)
            #check
            check_time_overlap(slots)
            #if no exception, go
            schedule_id = current_schedule_id
        else:
            #check
            check_time_overlap(schedule.slots)
            schedule_dict = schedule.dict()
            schedule_dict["doctor_id"] = doctor_id
            new_schedule = cls.create(**schedule_dict)
            schedule_id = new_schedule.id
        
        # Add to slot database
        slot_list = [
            {**slot.dict(), "schedule_id": schedule_id} for slot in schedule.slots
        ]
        Slots.insert_many(slot_list).execute()
    
    @classmethod
    def get_schedule_by_day(cls, date, user_id: int):
        """
            This function will return a list of slot, but this one will come with nested appointment,
            we can know appointment detail at once
            find by user_id and day (this user must be a doctor)
        """
        doctor_id = Doctors.get_id_by_user_id(user_id)
        schedule_id = cls.get_by_doctor_id_and_date(date, doctor_id)
        if schedule_id == 0: #If the doctor hasn't created the schedule yet
            return []
        return Slots.get_all_slots_by_schedule_id(schedule_id)
