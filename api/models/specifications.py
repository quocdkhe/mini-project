import peewee as p

from models.base import MyBaseModel
from schemas.specifications import SpecificationSchema
from datetime import datetime
from utils.exception import NotFoundException

class Specifications(MyBaseModel):
    name = p.CharField(max_length=50, null=False)
    description = p.TextField(null=False)
    image = p.CharField(max_length=255, null=False)

    @classmethod
    def create_new(cls, spec: SpecificationSchema, image_url: str):
        """
            Create a new specification
        """
        spec_dict = spec.dict()
        if image_url is not None:
            spec_dict["image"] = image_url
        new_spec = cls.create(**spec_dict)
        return new_spec.id
    
    @classmethod
    def get_list(cls):
        """
            Get a list, brief information of all specification
        """
        query = cls.select(cls.id, cls.name, cls.image)
        return list(query.dicts())

    @classmethod
    def get_details(cls, id: int):
        """
            Get specification details
        """
        spec = cls.select(cls.id, cls.name, cls.image, cls.description).where(cls.id == id).dicts().first()
        if spec is None:
            raise NotFoundException()
        return spec
    
    @classmethod
    def update_spec_info(cls, spec: SpecificationSchema, id: int, image_url: str):
        """
            Update specification information
        """
        spec_dict = spec.dict()
        spec_dict["updated_at"] = datetime.now()
        if image_url is not None:
            spec_dict["image"] = image_url
        query = cls.update(**spec_dict).where(cls.id == id)
        rows_updated = query.execute()
        
        if(rows_updated == 0):
            raise NotFoundException()