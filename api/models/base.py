from .__init__ import PeeweeBaseModel
import peewee as p
from datetime import datetime

class MyBaseModel(PeeweeBaseModel):
    id =  p.PrimaryKeyField()
    created_at = p.DateTimeField(default=datetime.now())
    updated_at = p.DateTimeField(default=datetime.now())