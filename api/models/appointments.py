import peewee as p
from peewee import JOIN
from models.base import MyBaseModel
from schemas.appointments import AppointmentUpdate, AppointmentCreate
from utils.exception import NotFoundException

class Appointments(MyBaseModel):
    slot_id = p.IntegerField(null=False)
    patient_id = p.IntegerField(null=False)
    is_paid = p.BooleanField(null=False)
    status = p.CharField(max_length=20, null=False, constraints=[
        p.Check("status IN ('pending', 'completed', 'cancelled')")
    ])
    reason_for_visiting = p.CharField(max_length=255, null=False)
    medical_record_file = p.CharField(max_length=255, null=True)


    @classmethod
    def update_status(cls, payload: AppointmentUpdate, mr_url: str, id: int):
        """
            This function will update the appointment status, base on doctor's decision
            If the update is completed, set is paid to true
        """
        appointment = cls.get_or_none(cls.id == id)
        if appointment == None:
            raise NotFoundException()
        
        appointment.status = payload.status
        if mr_url is not None:
            appointment.medical_record_file = mr_url
        if payload.status == "completed":
            appointment.is_paid = True
        appointment.save()
    
    @classmethod
    def create_new(cls, payload: AppointmentCreate, user_id: int):
        from models.patients import Patients
        patient_id = Patients.get_id_by_user_id(user_id)
        cls.create(
            slot_id = payload.slot_id,
            patient_id = patient_id,
            is_paid = False,
            status = "pending",
            reason_for_visiting = payload.reason_for_visiting
        )

    @classmethod
    def get_all_patient_appointments(cls, user_id: int):
        from models.clinics import Clinics
        from models.schedules import Schedules
        from models.slots import Slots
        from models.users import Users
        from models.doctors import Doctors
        from models.patients import Patients
        from models.reviews import Reviews

        patient_id = Patients.get_id_by_user_id(user_id)

        query = (
            cls.select(
                cls.id.alias('appointment_id'),
                Doctors.id.alias('doctor_id'),
                Reviews.id.alias('review_id'),
                Users.name.alias('doctor_name'),
                Clinics.name.alias('clinic_name'),
                Clinics.address.alias('clinic_address'),
                cls.status,
                cls.is_paid,
                cls.reason_for_visiting,
                Schedules.date,
                Slots.time_start,
                Slots.time_end
            )
            .join(Slots, on=(cls.slot_id == Slots.id))
            .join(Reviews, JOIN.LEFT_OUTER ,on=(Reviews.appointment_id == cls.id))
            .join(Schedules, on=(Slots.schedule_id == Schedules.id))
            .join(Doctors, on=(Schedules.doctor_id == Doctors.id))
            .join(Users, on=(Doctors.user_id == Users.id))
            .join(Clinics, on=(Doctors.clinic_id == Clinics.id))
            
            .where(cls.patient_id == patient_id)
        )
        return list(query.dicts())
    
    @classmethod
    def get_medical_record_file(cls, appointmentId: int):
        query = cls.select(cls.medical_record_file).where(cls.id == appointmentId).first()
        if query is None:
            raise NotFoundException()
        return query.medical_record_file

    
