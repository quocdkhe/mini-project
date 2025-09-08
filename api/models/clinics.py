import peewee as p
from .base import MyBaseModel
from schemas.clinics import ClinicSchema
from datetime import datetime 
from utils.exception import NotFoundException

class Clinics(MyBaseModel):
    name = p.CharField(max_length=50, null=False)
    address = p.CharField(max_length=50, null=False)
    city = p.CharField(max_length=10, null=False)
    description = p.TextField(null=False)
    image = p.CharField(max_length=255, null=True)

    @classmethod
    def create_a_new_clinic(cls, clinic: ClinicSchema, image_url: str):
        """
            Create a new clinic
        """
        clinic_dict = clinic.dict()
        if image_url is not None:
            clinic_dict["image"] = image_url
        new_clinic = cls.create(**clinic_dict)
        return new_clinic.id
    
    @classmethod
    def get_list_of_clinic(cls, city: str):
        """
            Get list of clinic with brief information
        """
        query = cls.select(cls.id, cls.name, cls.image)
        if city:
            query = query.where(cls.city == city)
        return list(query.dicts())
    
    @classmethod
    def get_clinic_details_by_id(cls, id: int):
        """
            Get all details about this clinic
        """
        clinic = cls.select(
            cls.id, cls.address, cls.name, cls.description, cls.image, cls.city
        ).where(cls.id == id).dicts().first()
        
        if clinic == None:
            raise NotFoundException()

        return clinic
    
    @classmethod
    def update_clinic_information(cls, clinic: ClinicSchema, id: int, image_url: str):
        """
            Update clinic information
        """
        updated_clinic = clinic.dict()
        updated_clinic["updated_at"] = datetime.now()
        if image_url is not None:
            updated_clinic["image"] = image_url
        query = cls.update(**updated_clinic).where(cls.id == id)
        rows_updated = query.execute()
        if rows_updated == 0:
            raise NotFoundException()