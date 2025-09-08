from pydantic import BaseModel, Field
from fastapi import Form

class SpecificationSchema(BaseModel):
    name: str = Field(max_length=50)
    description: str

def parse_specification_form(
    name: str = Form(...),
    description: str = Form(...)
) -> SpecificationSchema:
    return SpecificationSchema(name=name, description=description)