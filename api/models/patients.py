import peewee as p
from peewee import JOIN, fn

from datetime import datetime
from utils.exception import NotFoundException
from schemas.users import UserSchema
from .base import MyBaseModel
from .users import Users
from schemas.patients import PatientSchema

class Patients(MyBaseModel):
    user_id = p.ForeignKeyField(Users, backref='patients')
    date_of_birth = p.DateField(null=False)
    gender = p.CharField(choices=['male', 'female', 'other'], max_length=10, null=False)


    @classmethod
    def create_patient(cls, patient: PatientSchema):
        """
            Create patient account
        """
        #Save user first
        user = patient.user
        user_id = Users.create_user(user)
        print("Current user: ", user)
        # save patient
        patient_dict = patient.dict()
        del patient_dict["user"]
        patient_dict["user_id"] = user_id
        cls.create(**patient_dict)
        return user_id
    
    @classmethod
    def get_id_by_user_id(cls, user_id: int):
        return cls.select(cls.id).where(cls.user_id == user_id).first().id
    
    @classmethod
    def update_patient_detail(cls, user_id: int, patient: PatientSchema):
        user = patient.user
        Users.update_account(user, "", user_id)
        #update patient
        patient_dict = patient.dict()
        del patient_dict["user"]
        patient_dict["updated_at"] = datetime.now()
        query = cls.update(**patient_dict).where(cls.user_id == user_id)
        rows_updated = query.execute()

        if(rows_updated == 0):
            raise NotFoundException()

    @classmethod
    def get_details_by_id(cls, patient_id: int):
        from models.users import Users
        query = (cls.select(
            cls.id, cls.date_of_birth, cls.gender,
            fn.json_build_object(
                "id", Users.id, 
                "name", Users.name, 
                "phone", Users.phone, 
                "email", Users.email).alias("user")
            )
            .join(Users, on=(Users.id == cls.user_id))
            .where(cls.id == patient_id)
        )
        return query.dicts().first()