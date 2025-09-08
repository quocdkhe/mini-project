from pydantic import BaseModel
from datetime import date
from enum import Enum
from .users import UserSchema


class GenderEnum(str, Enum):
    male = "male"
    female = "female"
    other = "other"


class PatientSchema(BaseModel):
    user: UserSchema 
    date_of_birth: date
    gender: GenderEnum