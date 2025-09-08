import peewee as p
from peewee import JOIN, fn, Case
from utils.exception import SlotAlreadyBookedException
from .base import MyBaseModel

class Slots(MyBaseModel):
    schedule_id = p.IntegerField(null=False)
    time_start = p.TimeField()
    time_end = p.TimeField()
    price = p.IntegerField()

    @classmethod
    def get_all_slots_by_schedule_id(cls, schedule_id: int):
        from models.appointments import Appointments
        query = (
            cls.select(
                cls.id,
                cls.time_start,
                cls.time_end,
                cls.price,
                Case(
                    None,
                    (
                        (Appointments.id.is_null(), fn.json_build_object()),
                    ),
                    fn.json_build_object(
                        'id', Appointments.id,
                        'patient_id', Appointments.patient_id,
                        'is_paid', Appointments.is_paid,
                        'status', Appointments.status,
                        'reason_for_visiting', Appointments.reason_for_visiting,
                        'medical_record_file', Appointments.medical_record_file
                    )
                ).alias('appointment')
            )
            .join(Appointments, JOIN.LEFT_OUTER, on=(Appointments.slot_id == cls.id))
            .where(cls.schedule_id == schedule_id)
            .order_by(cls.time_start)
        )

        return list(query.dicts())

    @classmethod
    def delete_slot_by_id(cls, slot_id: int):
        """
            Try to delete slot by id, if can't => This slot is booked
        """
        try:
            cls.delete_by_id(slot_id)
        except:
            raise SlotAlreadyBookedException()
    
    @classmethod
    def get_slot_detail_by_id(cls, slot_id: int):
        from models.users import Users
        from models.doctors import Doctors
        from models.schedules import Schedules
        from models.clinics import Clinics

        slot_detail = (
            cls.select(
                Users.name.alias('doctor_name'),
                Users.avatar.alias('doctor_avatar'),
                cls.time_start, cls.time_end, cls.price,
                Schedules.date,
                Clinics.name.alias('clinic_name'),
                Clinics.address.alias('clinic_address')
            )
            .join(Schedules, on=(cls.schedule_id == Schedules.id))
            .join(Doctors, on=(Schedules.doctor_id == Doctors.id))
            .join(Users, on=(Doctors.user_id == Users.id))
            .join(Clinics, on=(Doctors.clinic_id == Clinics.id))
            .where(cls.id == slot_id)
        ).dicts().first()
        return slot_detail
    
    
