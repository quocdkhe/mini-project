import peewee as p
from peewee import fn
from datetime import datetime
from .base import MyBaseModel
from .users import Users
from utils.exception import NotFoundException
from schemas.doctors import DoctorSchema, DoctorUpdate

class Doctors(MyBaseModel):
    user_id = p.ForeignKeyField(Users, backref='doctors', on_delete='CASCADE')
    image = p.CharField(max_length=255, null=False)
    specification_id = p.IntegerField(null=False)
    clinic_id = p.IntegerField(null=False)
    short_desc = p.CharField(max_length=100, null=False)
    long_desc = p.TextField(null=False)


    @classmethod
    def create_new(cls, doctor: DoctorSchema):
        """
            Create a new doctor account 
        """
        #save user first
        user = doctor.user
        user_id = Users.create_user(user)
        doctor_dict = doctor.dict()
        doctor_dict["user_id"] = user_id
        #save doctor
        cls.create(**doctor_dict)
        return user_id
    
    @classmethod
    def update_info(cls, doctor: DoctorUpdate, user_id: int, avatar_url: str):
        """
            Update doctor account information
        """
        #update user first
        user = doctor.user
        Users.update_account(user, avatar_url, user_id)
        #update doctor account
        doctor_dict = doctor.dict()
        del doctor_dict["user"]
        doctor_dict["updated_at"] = datetime.now()
        query = cls.update(**doctor_dict).where(cls.user_id == user_id)
        rows_updated = query.execute()

        if(rows_updated == 0):
            raise NotFoundException()
    
    @classmethod
    def get_details(cls, id: int):
        """
            Get doctor account full information
        """
        doctor = cls.select(
            cls.id, cls.user_id, cls.image, cls.specification_id, 
            cls.clinic_id, cls.short_desc, cls.long_desc
        ).where(cls.user_id == id).dicts().first()

        if doctor is None:
            raise NotFoundException()

        user_id = doctor["user_id"]

        user = Users.get_account_details(user_id)
        doctor["user"] = user
        del doctor["user_id"]
        return doctor
    
    @classmethod
    def get_id_by_user_id(cls, user_id: int):
        """
            Get doctor_id by user_id, usually use when parsing from jwt
            when it has user_id only
        """
        query = cls.select(cls.id).where(cls.user_id == user_id).first()
        if query is None:
            raise NotFoundException()
        return query.id

    @classmethod
    def get_list_of_doctors(cls, city: str, specification_id: int, clinic_id: int):
        from models.users import Users
        from models.clinics import Clinics
        query = (
            cls.select(
                cls.id.alias('doctor_id'),
                Users.name.alias('doctor_name'),
                Users.avatar.alias('doctor_avatar'),
                Clinics.name.alias('clinic_name'),
                Clinics.address.alias('clinic_address'),
                Clinics.city.alias('clinics_city'),
                cls.short_desc
            )
            .join(Users, on=(cls.user_id == Users.id))
            .join(Clinics, on=(cls.clinic_id == Clinics.id))
        )

        if city:
            query = query.where(Clinics.city ** city)
        if specification_id != 0:
            query = query.where(cls.specification_id == specification_id)
        if clinic_id != 0:
            query = query.where(cls.clinic_id == clinic_id)
        return list(query.dicts())
    
    @classmethod
    def show_all_information(cls, doctor_id: int):
        from models.users import Users
        from models.clinics import Clinics
        doctor = (
            cls.select(
                Users.name.alias('doctor_name'),
                Users.avatar.alias('doctor_avatar'),
                Clinics.name.alias('clinic_name'),
                Clinics.address.alias('clinic_address'),
                Clinics.city.alias('clinics_city'),
                cls.short_desc,
                cls.long_desc
            )
            .join(Users, on=(cls.user_id == Users.id))
            .join(Clinics, on=(cls.clinic_id == Clinics.id))
            .where(cls.id == doctor_id)
        ).dicts().first()
        return doctor

    @classmethod
    def get_top_doctors(cls):
        from models.schedules import Schedules
        from models.slots import Slots
        from models.appointments import Appointments
        query = (
            Doctors
            .select(
                Doctors.id.alias('doctor_id'),
                Users.name,
                Users.avatar,
                fn.COUNT(Appointments.patient_id).alias('total_bookings')
            )
            .join(Users, on=(Doctors.user_id == Users.id))
            .join(Schedules, on=(Schedules.doctor_id == Doctors.id))
            .join(Slots, on=(Slots.schedule_id == Schedules.id))
            .join(Appointments, on=(Appointments.slot_id == Slots.id))
            .group_by(Doctors.id, Users.name, Users.avatar)
            .order_by(fn.COUNT(Appointments.patient_id).desc())
            .limit(5)
        )
        return list(query.dicts())



