import peewee as p
from .base import MyBaseModel
from schemas.reviews import ReviewCreate
from datetime import datetime


class Reviews(MyBaseModel):
    patient_id = p.IntegerField(null=False)
    doctor_id = p.IntegerField(null=False)
    appointment_id = p.IntegerField(null=False)
    comment = p.CharField(max_length=255, null=False)
    date = p.DateField(default=datetime.now())

    @classmethod
    def create_new(cls, payload: ReviewCreate,  user_id: int):
        from models.patients import Patients
        patient_id = Patients.get_id_by_user_id(user_id)
        review = payload.dict()
        review["patient_id"] = patient_id
        cls.create(**review)

    @classmethod
    def get_all_reviews_by_doctor_id(cls, doctor_id: int):
        from models.users import Users
        from models.patients import Patients
        query = (
            cls.select(
                Users.name.alias('patient_name'),
                cls.comment,
                cls.date 
            )
            .join(Patients, on=(cls.patient_id == Patients.id))
            .join(Users, on=(Patients.user_id == Users.id))
            .where(cls.doctor_id == doctor_id)
        )
        return list(query.dicts())

    

